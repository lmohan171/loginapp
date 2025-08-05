from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
import os
from datetime import datetime, timedelta
import secrets

app = Flask(__name__)
app.config['SECRET_KEY'] = secrets.token_hex(16)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///banking.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(hours=2)  # Session expires in 2 hours

db = SQLAlchemy(app)

# User model for banking customers
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    account_number = db.Column(db.String(10), unique=True, nullable=False)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    balance = db.Column(db.Float, default=0.0)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    last_login = db.Column(db.DateTime)
    failed_login_attempts = db.Column(db.Integer, default=0)
    account_locked_until = db.Column(db.DateTime)

# Transaction model for banking transactions
class Transaction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    transaction_type = db.Column(db.String(20), nullable=False)  # 'deposit', 'withdrawal', 'transfer'
    amount = db.Column(db.Float, nullable=False)
    description = db.Column(db.String(200))
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    balance_after = db.Column(db.Float, nullable=False)

# Login required decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please log in to access this page.', 'error')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# Generate unique account number
def generate_account_number():
    while True:
        account_num = ''.join([str(secrets.randbelow(10)) for _ in range(10)])
        if not User.query.filter_by(account_number=account_num).first():
            return account_num

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        confirm_password = request.form['confirm_password']
        first_name = request.form['first_name']
        last_name = request.form['last_name']

        # Validation
        if password != confirm_password:
            flash('Passwords do not match!', 'error')
            return render_template('register.html')

        if len(password) < 8:
            flash('Password must be at least 8 characters long!', 'error')
            return render_template('register.html')

        # Check if user already exists
        if User.query.filter_by(username=username).first():
            flash('Username already exists!', 'error')
            return render_template('register.html')

        if User.query.filter_by(email=email).first():
            flash('Email already registered!', 'error')
            return render_template('register.html')

        # Create new user
        account_number = generate_account_number()
        password_hash = generate_password_hash(password)
        
        new_user = User(
            account_number=account_number,
            username=username,
            email=email,
            password_hash=password_hash,
            first_name=first_name,
            last_name=last_name,
            balance=0.0
        )

        db.session.add(new_user)
        db.session.commit()

        flash('Account created successfully! Your account number is: ' + account_number, 'success')
        return redirect(url_for('login'))

    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        user = User.query.filter_by(username=username).first()

        if user and user.is_active:
            # Check if account is locked
            if user.account_locked_until and user.account_locked_until > datetime.utcnow():
                remaining_time = user.account_locked_until - datetime.utcnow()
                flash(f'Account is locked. Try again in {int(remaining_time.total_seconds() / 60)} minutes.', 'error')
                return render_template('login.html')

            if check_password_hash(user.password_hash, password):
                # Reset failed login attempts
                user.failed_login_attempts = 0
                user.last_login = datetime.utcnow()
                user.account_locked_until = None
                db.session.commit()

                session.permanent = True
                session['user_id'] = user.id
                session['username'] = user.username
                session['account_number'] = user.account_number

                flash('Login successful!', 'success')
                return redirect(url_for('dashboard'))
            else:
                # Increment failed login attempts
                user.failed_login_attempts += 1
                
                # Lock account after 5 failed attempts
                if user.failed_login_attempts >= 5:
                    user.account_locked_until = datetime.utcnow() + timedelta(minutes=30)
                    flash('Account locked for 30 minutes due to multiple failed login attempts.', 'error')
                else:
                    flash(f'Invalid credentials. {5 - user.failed_login_attempts} attempts remaining.', 'error')
                
                db.session.commit()
        else:
            flash('Invalid credentials or account is inactive.', 'error')

    return render_template('login.html')

@app.route('/dashboard')
@login_required
def dashboard():
    user = User.query.get(session['user_id'])
    recent_transactions = Transaction.query.filter_by(user_id=user.id).order_by(Transaction.timestamp.desc()).limit(5).all()
    return render_template('dashboard.html', user=user, transactions=recent_transactions)

@app.route('/transactions')
@login_required
def transactions():
    user = User.query.get(session['user_id'])
    page = request.args.get('page', 1, type=int)
    transactions = Transaction.query.filter_by(user_id=user.id).order_by(Transaction.timestamp.desc()).paginate(
        page=page, per_page=10, error_out=False)
    return render_template('transactions.html', user=user, transactions=transactions)

@app.route('/transfer', methods=['GET', 'POST'])
@login_required
def transfer():
    user = User.query.get(session['user_id'])
    
    if request.method == 'POST':
        recipient_account = request.form['recipient_account']
        amount = float(request.form['amount'])
        description = request.form['description']

        if amount <= 0:
            flash('Transfer amount must be positive!', 'error')
            return render_template('transfer.html', user=user)

        if amount > user.balance:
            flash('Insufficient funds!', 'error')
            return render_template('transfer.html', user=user)

        recipient = User.query.filter_by(account_number=recipient_account).first()
        if not recipient:
            flash('Recipient account not found!', 'error')
            return render_template('transfer.html', user=user)

        if recipient.id == user.id:
            flash('Cannot transfer to your own account!', 'error')
            return render_template('transfer.html', user=user)

        # Perform transfer
        user.balance -= amount
        recipient.balance += amount

        # Record transactions
        sender_transaction = Transaction(
            user_id=user.id,
            transaction_type='transfer',
            amount=-amount,
            description=f'Transfer to {recipient_account}: {description}',
            balance_after=user.balance
        )

        recipient_transaction = Transaction(
            user_id=recipient.id,
            transaction_type='transfer',
            amount=amount,
            description=f'Transfer from {user.account_number}: {description}',
            balance_after=recipient.balance
        )

        db.session.add(sender_transaction)
        db.session.add(recipient_transaction)
        db.session.commit()

        flash(f'Transfer of ${amount:.2f} to {recipient_account} successful!', 'success')
        return redirect(url_for('dashboard'))

    return render_template('transfer.html', user=user)

@app.route('/deposit', methods=['GET', 'POST'])
@login_required
def deposit():
    user = User.query.get(session['user_id'])
    
    if request.method == 'POST':
        amount = float(request.form['amount'])
        description = request.form.get('description', 'Deposit')

        if amount <= 0:
            flash('Deposit amount must be positive!', 'error')
            return render_template('deposit.html', user=user)

        user.balance += amount

        transaction = Transaction(
            user_id=user.id,
            transaction_type='deposit',
            amount=amount,
            description=description,
            balance_after=user.balance
        )

        db.session.add(transaction)
        db.session.commit()

        flash(f'Deposit of ${amount:.2f} successful!', 'success')
        return redirect(url_for('dashboard'))

    return render_template('deposit.html', user=user)

@app.route('/withdraw', methods=['GET', 'POST'])
@login_required
def withdraw():
    user = User.query.get(session['user_id'])
    
    if request.method == 'POST':
        amount = float(request.form['amount'])
        description = request.form.get('description', 'Withdrawal')

        if amount <= 0:
            flash('Withdrawal amount must be positive!', 'error')
            return render_template('withdraw.html', user=user)

        if amount > user.balance:
            flash('Insufficient funds!', 'error')
            return render_template('withdraw.html', user=user)

        user.balance -= amount

        transaction = Transaction(
            user_id=user.id,
            transaction_type='withdrawal',
            amount=-amount,
            description=description,
            balance_after=user.balance
        )

        db.session.add(transaction)
        db.session.commit()

        flash(f'Withdrawal of ${amount:.2f} successful!', 'success')
        return redirect(url_for('dashboard'))

    return render_template('withdraw.html', user=user)

@app.route('/profile')
@login_required
def profile():
    user = User.query.get(session['user_id'])
    return render_template('profile.html', user=user)

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out successfully.', 'success')
    return redirect(url_for('index'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000)