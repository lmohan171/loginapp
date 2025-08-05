# SecureBank - Flask Banking Application

A modern, secure banking login application built with Flask, featuring user authentication, transaction management, and a responsive web interface.

## Features

### 🔐 Security
- **Secure Authentication**: Flask-Login with session management
- **Password Hashing**: bcrypt for secure password storage
- **CSRF Protection**: Flask-WTF with CSRF tokens
- **Rate Limiting**: Flask-Limiter to prevent brute force attacks
- **Input Validation**: Comprehensive form validation with WTForms

### 💼 Banking Features
- **User Registration & Login**: Secure account creation and authentication
- **Account Dashboard**: Overview of account balance and recent transactions
- **Transaction History**: Paginated transaction records with filtering
- **Account Management**: View account details and information

### 🎨 User Interface
- **Responsive Design**: Mobile-first Bootstrap 5 interface
- **Modern UI**: Clean, professional banking interface
- **Interactive Elements**: Smooth animations and hover effects
- **Accessibility**: Screen reader friendly and keyboard navigable

### 🛡️ Additional Security Features
- **Rate Limiting**: 5 login attempts per minute, 3 registration attempts per minute
- **Error Handling**: Custom error pages (404, 500, 429)
- **Environment Variables**: Secure configuration management
- **SQL Injection Prevention**: SQLAlchemy ORM protection

## Demo Account

Try the application with the pre-configured demo account:

- **Username**: `demo`
- **Password**: `demo123456`
- **Account Balance**: $2,500.00
- **Features**: View balance, browse transactions, explore dashboard

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Quick Start

1. **Clone or download the project**
   ```bash
   cd /workspace
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables** (optional)
   ```bash
   # Edit .env file to customize settings
   nano .env
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Access the application**
   - Open your browser and go to: `http://localhost:5000`
   - Try the demo account or create a new account

## Application Structure

```
/workspace/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── .env                  # Environment variables
├── banking_app.db        # SQLite database (created automatically)
└── templates/            # HTML templates
    ├── base.html         # Base template with navigation
    ├── index.html        # Homepage
    ├── login.html        # Login page
    ├── register.html     # Registration page
    ├── dashboard.html    # User dashboard
    ├── transactions.html # Transaction history
    └── errors/           # Error pages
        ├── 404.html      # Page not found
        ├── 500.html      # Server error
        └── 429.html      # Rate limit exceeded
```

## Database Models

### User Model
- `id`: Primary key
- `username`: Unique username (3-80 characters)
- `email`: Unique email address
- `password_hash`: bcrypt hashed password
- `account_number`: 10-digit unique account number
- `balance`: Account balance (default: $1,000.00)
- `created_at`: Account creation timestamp
- `last_login`: Last login timestamp

### Transaction Model
- `id`: Primary key
- `user_id`: Foreign key to User
- `transaction_type`: 'deposit', 'withdrawal', or 'transfer'
- `amount`: Transaction amount
- `description`: Transaction description
- `timestamp`: Transaction timestamp

## Configuration

### Environment Variables (.env)
```env
SECRET_KEY=your-secret-key-change-this-in-production
DATABASE_URL=sqlite:///banking_app.db
FLASK_ENV=development
FLASK_DEBUG=True
```

### Security Settings
- **Rate Limits**: 200 requests per day, 50 per hour (global)
- **Login Rate Limit**: 5 attempts per minute
- **Registration Rate Limit**: 3 attempts per minute
- **Password Requirements**: Minimum 8 characters
- **Session Management**: Secure cookies with remember-me functionality

## API Endpoints

| Method | Endpoint | Description | Authentication |
|--------|----------|-------------|----------------|
| GET | `/` | Homepage | No |
| GET/POST | `/login` | User login | No |
| GET/POST | `/register` | User registration | No |
| GET | `/dashboard` | User dashboard | Required |
| GET | `/transactions` | Transaction history | Required |
| GET | `/logout` | User logout | Required |

## Technologies Used

### Backend
- **Flask 3.0.0**: Web framework
- **Flask-SQLAlchemy**: Database ORM
- **Flask-Login**: User session management
- **Flask-WTF**: Form handling and CSRF protection
- **Flask-Limiter**: Rate limiting
- **bcrypt**: Password hashing
- **python-dotenv**: Environment variable management

### Frontend
- **Bootstrap 5.3.0**: CSS framework
- **Font Awesome 6.4.0**: Icons
- **Google Fonts (Inter)**: Typography
- **Custom CSS**: Enhanced styling and animations

### Database
- **SQLite**: Default database (development)
- **SQLAlchemy**: ORM for database operations

## Security Considerations

1. **Password Security**: Passwords are hashed using bcrypt with salt
2. **CSRF Protection**: All forms protected with CSRF tokens
3. **Rate Limiting**: Prevents brute force attacks
4. **Input Validation**: Server-side validation for all user inputs
5. **SQL Injection Prevention**: SQLAlchemy ORM prevents SQL injection
6. **Secure Sessions**: Flask-Login manages secure user sessions
7. **Environment Variables**: Sensitive data stored in environment variables

## Future Enhancements

- [ ] Email verification for registration
- [ ] Two-factor authentication (2FA)
- [ ] Money transfer functionality
- [ ] Bill payment system
- [ ] Account statements and exports
- [ ] Mobile responsive improvements
- [ ] Real-time notifications
- [ ] Transaction search and filtering
- [ ] Account settings management
- [ ] Admin panel for user management

## Troubleshooting

### Common Issues

1. **Database not found**: The database is created automatically on first run
2. **Permission errors**: Ensure you have write permissions in the project directory
3. **Port already in use**: Change the port in `app.py` if 5000 is occupied
4. **Missing dependencies**: Run `pip install -r requirements.txt`

### Development Mode

To run in development mode with debug information:
```bash
export FLASK_ENV=development
export FLASK_DEBUG=True
python app.py
```

### Production Deployment

For production deployment:
1. Set `FLASK_ENV=production` in environment
2. Use a production WSGI server (gunicorn, uWSGI)
3. Configure a reverse proxy (nginx, Apache)
4. Use PostgreSQL or MySQL instead of SQLite
5. Set up SSL/TLS certificates
6. Configure proper logging and monitoring

## License

This project is created for educational and demonstration purposes. Feel free to use and modify as needed.

## Support

For issues or questions about this banking application, please check the code comments and documentation within the source files.
