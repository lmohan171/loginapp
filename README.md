# SecureBank - Flask Banking Application

A secure, modern banking application built with Flask that provides a complete banking experience with user authentication, account management, and transaction processing.

## 🏦 Features

### 🔐 Security Features
- **256-bit SSL Encryption** - Bank-level security for all transactions
- **Password Hashing** - Secure password storage using Werkzeug
- **Account Lockout Protection** - Automatic account locking after 5 failed login attempts
- **Session Management** - Secure session handling with 2-hour timeout
- **CSRF Protection** - Built-in CSRF protection
- **Input Validation** - Comprehensive form validation and sanitization

### 💳 Banking Features
- **User Registration** - Secure account creation with unique account numbers
- **Login System** - Multi-factor authentication ready
- **Dashboard** - Real-time account overview and statistics
- **Money Transfers** - Secure inter-account transfers
- **Deposits & Withdrawals** - Complete transaction management
- **Transaction History** - Detailed transaction logs with pagination
- **Account Profile** - User profile management

### 🎨 User Interface
- **Modern Design** - Bootstrap 5 with custom styling
- **Responsive Layout** - Mobile-friendly interface
- **Interactive Elements** - Real-time form validation and previews
- **Animations** - Smooth transitions and hover effects
- **Accessibility** - WCAG compliant design

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd securebank
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Access the application**
   Open your browser and navigate to `http://localhost:5000`

## 📁 Project Structure

```
securebank/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── templates/            # HTML templates
│   ├── base.html         # Base template
│   ├── index.html        # Landing page
│   ├── login.html        # Login form
│   ├── register.html     # Registration form
│   ├── dashboard.html    # User dashboard
│   ├── transactions.html # Transaction history
│   ├── deposit.html      # Deposit form
│   ├── withdraw.html     # Withdrawal form
│   ├── transfer.html     # Transfer form
│   └── profile.html      # User profile
├── static/               # Static files
│   ├── css/
│   │   └── style.css     # Custom styles
│   └── js/
│       └── script.js     # JavaScript functionality
└── banking.db            # SQLite database (created automatically)
```

## 🔧 Configuration

### Environment Variables
The application uses the following configuration:

- `SECRET_KEY`: Automatically generated secure key
- `SQLALCHEMY_DATABASE_URI`: SQLite database path
- `PERMANENT_SESSION_LIFETIME`: Session timeout (2 hours)

### Database
The application uses SQLite for simplicity. For production, consider using PostgreSQL or MySQL.

## 🎯 Usage Guide

### 1. Account Registration
1. Visit the homepage and click "Open Account"
2. Fill in your personal information
3. Create a strong password (minimum 8 characters)
4. Submit the form to create your account
5. Note your unique 10-digit account number

### 2. Login
1. Use your username and password to log in
2. The system will track failed login attempts
3. After 5 failed attempts, your account will be locked for 30 minutes

### 3. Banking Operations
- **Dashboard**: View account balance and recent transactions
- **Deposit**: Add money to your account
- **Withdraw**: Remove money from your account
- **Transfer**: Send money to other account holders
- **Transactions**: View complete transaction history

### 4. Security Best Practices
- Always log out when using public computers
- Never share your login credentials
- Use strong, unique passwords
- Monitor your transaction history regularly

## 🛡️ Security Features Explained

### Password Security
- Passwords are hashed using Werkzeug's `generate_password_hash()`
- Salt is automatically added to prevent rainbow table attacks
- Password strength validation ensures strong passwords

### Account Protection
- Failed login attempts are tracked and limited
- Account lockout prevents brute force attacks
- Session timeout ensures automatic logout

### Transaction Security
- All transactions are validated server-side
- Insufficient funds protection
- Transaction logging for audit trails

## 🧪 Testing

### Manual Testing
1. Create multiple test accounts
2. Test all banking operations
3. Verify security features (account lockout, session timeout)
4. Test responsive design on different devices

### Security Testing
- Test SQL injection prevention
- Verify XSS protection
- Check CSRF token implementation
- Test account lockout functionality

## 🚀 Deployment

### Development
```bash
python app.py
```

### Production
For production deployment, consider:

1. **Use a production WSGI server**
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```

2. **Set up HTTPS**
   - Use a reverse proxy (Nginx/Apache)
   - Obtain SSL certificates (Let's Encrypt)

3. **Database**
   - Use PostgreSQL or MySQL instead of SQLite
   - Set up database backups

4. **Environment Variables**
   ```bash
   export FLASK_ENV=production
   export SECRET_KEY=your-secure-secret-key
   ```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## ⚠️ Disclaimer

This is a demonstration application for educational purposes. It should not be used for actual banking operations without proper security audits and compliance with financial regulations.

## 🆘 Support

For support or questions:
- Create an issue in the repository
- Check the documentation
- Review the code comments

## 🔄 Updates

### Version 1.0.0
- Initial release
- Complete banking functionality
- Security features implemented
- Responsive design
- Modern UI/UX

---

**Built with ❤️ using Flask and Bootstrap**
