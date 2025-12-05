# Setup Instructions

## Prerequisites
- Python 3.11+
- Virtual environment (recommended)
- Database: SQLite (default) or PostgreSQL (optional)

## Install
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirment.txt
```

## Configure (Optional PostgreSQL)
Set environment variables before running server:
- DB_ENGINE=django.db.backends.postgresql
- DB_NAME=your_db
- DB_USER=your_user
- DB_PASSWORD=your_password
- DB_HOST=localhost
- DB_PORT=5432

## Migrate
```bash
python manage.py makemigrations
python manage.py migrate
```

## Create Demo Data
```bash
python manage.py init_demo_data
```
- Admin login: username `admin`, password `admin123`
- User login: username `demo`, password `demo123`

## Run
```bash
python manage.py runserver
```
Visit:
- http://127.0.0.1:8000/ — Website
- http://127.0.0.1:8000/admin/ — Admin

## Payment Gateways
Implement provider SDKs and keys in `payments/gateways.py` and `payments.models.PaymentSettings` via Admin:
- Stripe: `stripe_secret`
- PayPal: `paypal_client_id`, `paypal_secret`
- eSewa: `esewa_merchant_id`
- Khalti: `khalti_public_key`, `khalti_secret_key`
- IME Pay: `imepay_merchant_code`

Create views to call gateway `create_payment` and handle callbacks to update `Payment.status` and `Order.payment_status`.

## Email
Set your SMTP in environment or Django settings (additionally) to enable password reset emails.
Example (Gmail):
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your@email.com'
EMAIL_HOST_PASSWORD = 'app_password'
```
Manage business email and team emails in Admin (`EmailSettings` and `TeamMember`).

## Media/Static
- Uploads saved under `media/`
- Static assets under `static/`

## Notes
- Color scheme: Yellow + Green + White
- Fully responsive basic theme; customize `static/css/style.css`
- Extend templates for animations and advanced UI as needed
