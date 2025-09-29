# My Big Sister - Personal Life Assistant

A Django-based personal life assistant application that helps users manage their daily tasks, events, and shortcuts with a dashboard-style interface.

## Features

- **Task Management**: "Did I..." tasks with completion tracking and recurring functionality
- **Event Planning**: "When is..." events with date/time scheduling
- **Quick Access**: "Where is..." shortcuts for quick link access
- **Admin Panel**: Content management for announcements, tips, quotes, and YouTube videos
- **User Authentication**: Django Allauth with Microsoft 365 OAuth email integration
- **Purple-themed Video Widget**: "How do I..." YouTube videos displayed as clickable thumbnails

## Microsoft 365 OAuth Email Configuration

This application uses Microsoft 365 OAuth 2.0 authentication for sending password reset emails, which provides modern, secure authentication that works with organizational security policies.

### Prerequisites

- Microsoft 365 business account with admin access
- Azure Active Directory (Microsoft Entra ID) admin privileges
- Domain configured with Microsoft 365

### Azure App Registration Setup

#### Step 1: Create App Registration

1. **Go to Azure Portal**: https://portal.azure.com
2. **Navigate to**: App registrations
3. **Click**: "+ New registration"
4. **Configure**:
   - **Name**: `My Big Sister Email App` (or preferred name)
   - **Supported account types**: "Accounts in this organizational directory only"
   - **Redirect URI**: Leave blank
5. **Click**: "Register"

#### Step 2: Get Credentials

From the app **Overview** page, copy these values:
- **Application (client) ID**
- **Directory (tenant) ID**

#### Step 3: Create Client Secret

1. **Go to**: "Certificates & secrets"
2. **Click**: "+ New client secret"
3. **Description**: `Django Email Secret`
4. **Expires**: Select "24 months"
5. **Click**: "Add"
6. **⚠️ IMPORTANT**: Copy the secret value immediately (won't be shown again)

#### Step 4: Set API Permissions

1. **Go to**: "API permissions"
2. **Click**: "+ Add a permission"
3. **Select**: "Microsoft Graph"
4. **Choose**: "Application permissions"
5. **Find and check**: ✅ **Mail.Send**
6. **Click**: "Add permissions"
7. **Click**: "Grant admin consent" → "Yes"

### Django Configuration

#### Environment Variables

Set these secrets in your Replit project:

```bash
MICROSOFT_CLIENT_ID=your-application-id
MICROSOFT_CLIENT_SECRET=your-client-secret-value
MICROSOFT_TENANT_ID=your-tenant-id
DEFAULT_FROM_EMAIL=admin@yourdomain.com
```

#### Email Backend

The application automatically detects OAuth credentials and uses the custom OAuth email backend:

```python
# In settings.py
if all([MICROSOFT_CLIENT_ID, MICROSOFT_CLIENT_SECRET, MICROSOFT_TENANT_ID]):
    EMAIL_BACKEND = 'accounts.oauth_email_backend.OAuth2EmailBackend'
else:
    EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
```

### How It Works

1. **OAuth Flow**: The email backend uses Microsoft Authentication Library (MSAL) to acquire access tokens
2. **Graph API**: Emails are sent via Microsoft Graph API instead of SMTP
3. **Authentication**: Client credentials flow with application permissions
4. **Security**: Works with Security Defaults enabled and organizational policies

### Testing Email Functionality

Test the OAuth email setup:

```bash
python manage.py shell -c "
from django.core.mail import send_mail
from django.conf import settings

send_mail(
    'Test Email',
    'OAuth email is working!',
    settings.DEFAULT_FROM_EMAIL,
    ['test@example.com'],
    fail_silently=False,
)
print('Email sent successfully!')
"
```

### Password Reset Flow

Users can reset passwords via:
1. Login page → "Forgot Password"
2. Enter email address
3. Receive reset email via OAuth
4. Follow link to reset password

### Troubleshooting

#### Common Issues

**OAuth Token Errors**:
- Verify client secret hasn't expired
- Check tenant ID is correct
- Ensure application permissions are granted

**Graph API Errors**:
- Confirm sender email has proper permissions
- Verify Mail.Send permission is granted with admin consent
- Check if sender email exists in your organization

**Permission Denied**:
- Ensure admin consent was granted for Mail.Send permission
- Verify the application has proper API permissions in Azure

#### Verification Commands

Check OAuth configuration:
```bash
python manage.py shell -c "
from django.conf import settings
print(f'Client ID set: {bool(settings.MICROSOFT_CLIENT_ID)}')
print(f'Client Secret set: {bool(settings.MICROSOFT_CLIENT_SECRET)}')
print(f'Tenant ID set: {bool(settings.MICROSOFT_TENANT_ID)}')
print(f'Email Backend: {settings.EMAIL_BACKEND}')
"
```

### Security Notes

- **Client Secret Security**: Store securely, rotate regularly
- **Least Privilege**: Application only has Mail.Send permission
- **Modern Authentication**: Uses OAuth 2.0, not deprecated basic auth
- **Future-Proof**: Compatible with Microsoft's authentication roadmap

### Fallback Options

If OAuth setup fails, the system falls back to:
- Console email backend for development
- Can be configured for other email services (SendGrid, etc.)

## Installation & Setup

### Development Setup

1. **Clone repository**
2. **Install dependencies**: `pip install -r requirements.txt`
3. **Configure environment variables** (see OAuth section above)
4. **Run migrations**: `python manage.py migrate`
5. **Create superuser**: `python manage.py createsuperuser`
6. **Start server**: `python manage.py runserver 0.0.0.0:5000`

### Production Deployment

For production deployment on Replit:
1. **Configure domain**: Set up custom domain DNS
2. **Environment variables**: Set all required secrets
3. **Static files**: Configure for production serving
4. **Deploy**: Use Replit's Autoscale deployment

## Project Structure

```
my-big-sister/
├── accounts/                 # User authentication and main app
│   ├── oauth_email_backend.py   # Custom OAuth email backend
│   ├── views.py             # Main application views
│   └── templates/           # Django templates
├── admin_panel/             # Admin content management
├── django_project/          # Django project settings
├── attached_assets/         # Static assets and uploads
└── frontend/               # Angular frontend (optional)
```

## Dependencies

- **Django 5.0.2**: Web framework
- **django-allauth**: User authentication
- **msal**: Microsoft Authentication Library
- **requests**: HTTP library for Graph API calls
- **Additional**: See requirements.txt for full list

## Contributing

1. Fork the repository
2. Create feature branch
3. Make changes
4. Test OAuth email functionality
5. Submit pull request

## License

[Your License Here]

## Support

For issues related to:
- **OAuth setup**: Check Azure app registration and permissions
- **Email delivery**: Verify Microsoft 365 configuration
- **Application bugs**: Check Django logs and debug mode

---

*Last updated: September 2025*