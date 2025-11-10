# My Big Sister - Technical Specification Document

## Project Overview

**My Big Sister** is a Django-based personal life assistant web application designed to help users manage their daily tasks, events, and shortcuts in a centralized, intuitive dashboard. The application features user authentication, an admin panel for content management, YouTube video integration, and a cohesive pink-themed user interface with full mobile responsiveness.

## System Architecture

### Backend Framework
- **Framework**: Django 5.0.2
- **Language**: Python 3.x
- **Database**: SQLite (Django default)
- **API**: Django REST Framework
- **Template Engine**: Django Templates with Jinja2 syntax

### Frontend Architecture
- **Primary Interface**: Server-side rendered Django templates
- **Styling**: Custom CSS with responsive design
- **JavaScript**: Vanilla JavaScript for interactive features
- **Design Theme**: Pink/purple gradient color scheme
- **Responsive Design**: Mobile-first approach with 768px breakpoint

### Authentication System
- **Framework**: Django Allauth
- **Methods**: Email-based authentication (no username requirement)
- **Social Auth**: Configured for Google, Apple, Facebook (via Allauth)
- **OAuth**: Microsoft 365 OAuth email authentication support
- **Session Management**: Django built-in session framework

## Core Features

### 1. User Dashboard

The main dashboard provides three primary widget sections:

#### A. "Did I..." Widget (Task Management)
**Purpose**: Track daily tasks with completion tracking

**Features**:
- Create new tasks with custom titles
- Mark tasks as complete/incomplete with checkboxes
- Toggle between one-time and recurring tasks
- Recurring tasks automatically reset daily
- Custom task ordering via drag-and-drop
- Inline editing of task titles
- Delete tasks with confirmation
- Keyboard shortcuts for navigation (Arrow keys, Space, Delete)

**Data Model**:
```python
Task:
- title (CharField, max_length=200)
- completed (BooleanField, default=False)
- is_recurring (BooleanField, default=False)
- last_reset (DateField, default=today)
- order (IntegerField, default=0)
- user (ForeignKey to User)
- created_at (DateTimeField, auto_now_add=True)
```

#### B. "When is..." Widget (Event Management)
**Purpose**: Track upcoming events and appointments

**Features**:
- Add events with title and date/time
- Edit event details inline
- Update event datetime with calendar picker
- Delete events with confirmation
- Sort events chronologically
- Visual date/time display
- Keyboard navigation support

**Data Model**:
```python
Event:
- title (CharField, max_length=200)
- event_date (DateField, null=True, blank=True)
- event_time (TimeField, null=True, blank=True)
- user (ForeignKey to User)
- created_at (DateTimeField, auto_now_add=True)
```

#### C. "Where is..." Widget (Quick Access Links)
**Purpose**: Store and organize important links

**Features**:
- Add shortcuts with title and URL
- Custom ordering via drag-and-drop
- Inline editing of title and URL
- Delete shortcuts with confirmation
- Visual link organization
- Click to open links in new tab

**Data Model**:
```python
Shortcut:
- title (CharField, max_length=200)
- url (URLField)
- order (IntegerField, default=0)
- user (ForeignKey to User)
- created_at (DateTimeField, auto_now_add=True)
```

### 2. Admin Panel

**Purpose**: Allow administrators to manage content visible to all users

#### Admin Content Management
**Features**:
- Create and manage homepage sections
- Support for multiple content types:
  - Announcements
  - Tips of the Day
  - Quotes
  - Widget Notes
  - YouTube Videos ("How do I..." tutorials)
- Content visibility controls (active/inactive)
- Custom ordering of content sections
- User attribution for created content

**Data Model**:
```python
HomePageSection:
- title (CharField, max_length=200)
- content (TextField)
- section_type (CharField, choices=[
    'announcement', 'tip', 'quote', 
    'widget_note', 'youtube_video'
  ])
- youtube_url (URLField, optional)
- is_active (BooleanField, default=True)
- order (IntegerField, default=0)
- created_by (ForeignKey to User)
- created_at (DateTimeField, auto_now_add=True)
```

#### Widget Customization
**Purpose**: Customize widget appearance and behavior

**Data Model**:
```python
WidgetCustomization:
- widget_name (CharField, choices=[
    'did-i', 'when-is', 'where-is'
  ])
- custom_title (CharField, max_length=100)
- custom_description (TextField)
- is_enabled (BooleanField, default=True)
```

### 3. YouTube Video Integration

**Purpose**: Display tutorial videos as "How do I..." content

#### Features:
- **Thumbnail Display**: Videos shown as clickable thumbnails with play button overlay
- **Video Player**: Dedicated player page opens in new window
- **URL Parsing**: Supports multiple YouTube URL formats:
  - Standard: `youtube.com/watch?v=VIDEO_ID`
  - Shorts: `youtube.com/shorts/VIDEO_ID`
  - Short URLs: `youtu.be/VIDEO_ID`
  - Embed URLs: `youtube.com/embed/VIDEO_ID`
- **Thumbnail Quality**: High-quality thumbnails (hqdefault.jpg)
- **Autoplay**: Videos start automatically when player opens
- **Branding**: Custom player page with purple gradient theme
- **Security**: Login required to access video player

#### Implementation:
```python
# Model methods
get_youtube_video_id() -> str
get_youtube_thumbnail_url() -> str

# View
video_player(request, video_id) -> HttpResponse

# URL
/video-player/<video_id>/?title=<title>
```

### 4. User Interface Design

#### Color Scheme:
- **Primary**: Pink (#FF69B4 gradients)
- **Secondary**: Blue (#4169E1 for signup)
- **Admin Content**: Purple gradients (#9C27B0, #673AB7)
- **Tasks Widget**: Cyan gradient (#87CEEB, #4682B4)
- **Events Widget**: Green gradient (#4CAF50, #45a049)
- **Shortcuts Widget**: Pink gradient (#FFB6C1, #FF69B4)

#### Typography:
- **Font Family**: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif
- **Header**: Bold, large text for emphasis
- **Body**: Clean, readable sizing

#### Layout:
- **Dashboard Grid**: CSS Grid with 3-column layout (desktop)
- **Single Column**: Mobile devices (< 768px)
- **Responsive Cards**: Widgets adapt to screen size
- **Drag & Drop**: Visual feedback during reordering

### 5. Mobile Responsiveness

#### Viewport Configuration:
```html
<meta name="viewport" content="width=device-width, initial-scale=1.0">
```

#### Responsive Features:
- **Touch-Friendly**: Minimum 44px button heights for iOS
- **Single Column Layout**: Mobile devices show widgets stacked
- **Font Scaling**: Adjusted font sizes for readability
- **Touch Gestures**: Optimized for mobile interaction
- **Responsive Grid**: Adapts from 3 columns (desktop) to 1 column (mobile)

#### Breakpoint:
```css
@media (max-width: 768px) {
  .dashboard {
    grid-template-columns: 1fr;
  }
  /* Additional mobile-specific styles */
}
```

### 6. Interactive Features

#### Edit Mode System:
- **Toggle**: Click + button to enable/disable editing
- **Visual Feedback**: Button changes from + to − when active
- **Auto-Enable**: Clicking "Add new item" automatically enables edit mode
- **Drag & Drop**: Only enabled in edit mode for safety

#### Keyboard Navigation:
- **Arrow Keys**: Navigate between items in lists
- **Spacebar**: Toggle task completion
- **Delete Key**: Remove focused item
- **Enter Key**: Edit event datetime
- **+ or A Key**: Add new item to focused widget

#### AJAX Operations:
- **Real-time Updates**: Changes save without page reload
- **Instant Feedback**: UI updates immediately
- **Error Handling**: Graceful failure with user notifications

## API Endpoints

### Task Management:
```
POST   /add-task/                    - Create new task
POST   /toggle-task/<id>/            - Toggle completion status
POST   /toggle-recurring/<id>/       - Toggle recurring flag
POST   /update-task/<id>/            - Update task title
POST   /update-task-order/           - Reorder tasks
DELETE /delete-task/<id>/            - Delete task
```

### Event Management:
```
POST   /add-event/                   - Create new event
POST   /update-event/<id>/           - Update event details
POST   /update-event-datetime/<id>/  - Update event date/time
GET    /get-event/<id>/              - Retrieve event data
DELETE /delete-event/<id>/           - Delete single event
DELETE /delete-events/               - Bulk delete events
```

### Shortcut Management:
```
POST   /add-shortcut/                - Create new shortcut
POST   /update-shortcut/<id>/        - Update shortcut
POST   /update-shortcut-order/       - Reorder shortcuts
DELETE /delete-shortcut/<id>/        - Delete shortcut
```

### REST API:
```
GET    /api/tasks/                   - List user tasks (REST)
POST   /api/tasks/                   - Create task (REST)
GET    /api/tasks/<id>/              - Retrieve task (REST)
PUT    /api/tasks/<id>/              - Update task (REST)
DELETE /api/tasks/<id>/              - Delete task (REST)
```

### Video Player:
```
GET    /video-player/<video_id>/    - Display YouTube video player
```

## Authentication & Authorization

### Authentication Pages:
- **Landing Page**: Public homepage with login/signup buttons
- **Login Page**: Email and password authentication
- **Signup Page**: Email-based registration
- **Password Reset**: Standard Django password recovery
- **Email Verification**: Optional email confirmation (Allauth)

### Access Control:
- **Dashboard**: Login required
- **API Endpoints**: User-specific data filtering
- **Admin Panel**: Staff user permissions required
- **Video Player**: Login required for access

### Session Management:
- **Django Sessions**: Server-side session storage
- **CSRF Protection**: Django CSRF middleware enabled
- **Secure Cookies**: HTTPOnly and Secure flags configured

## Configuration & Deployment

### Environment Variables:
```
DEFAULT_FROM_EMAIL           - Email sender address
EMAIL_BACKEND               - Email service backend
EMAIL_HOST_USER             - SMTP username
EMAIL_HOST_PASSWORD         - SMTP password
MICROSOFT_CLIENT_ID         - OAuth client ID
MICROSOFT_CLIENT_SECRET     - OAuth client secret
MICROSOFT_TENANT_ID         - OAuth tenant ID
SENDGRID_API_KEY           - SendGrid API key (optional)
```

### Django Settings:
```python
DEBUG = True
ALLOWED_HOSTS = [
    '.replit.dev',
    '.replit.app', 
    '.repl.run',
    '127.0.0.1',
    'localhost',
    'mybigsister.org',
    'www.mybigsister.org'
]
CSRF_TRUSTED_ORIGINS = [
    'https://*.replit.dev',
    'https://*.replit.app',
    'https://*.repl.run'
]
```

### Production Deployment:
```python
# Deploy configuration (Replit)
deployment_target = 'autoscale'
build = None
run = ['gunicorn', '--bind=0.0.0.0:5000', '--reuse-port', 'django_project.wsgi:application']
```

### Development Server:
```bash
python manage.py runserver 0.0.0.0:5000
```

### Static Files:
- **STATIC_URL**: `/static/`
- **STATICFILES_DIRS**: Project-level static files
- **WhiteNoise**: Static file serving in production

## Database Schema

### User Model:
- Django built-in User model
- Extended with Allauth profile

### Custom Models:
1. **Task**: User tasks with completion and recurrence
2. **Event**: User events with date/time
3. **Shortcut**: User URL bookmarks
4. **HomePageSection**: Admin-managed content
5. **WidgetCustomization**: Widget appearance settings

### Relationships:
- All user data models have ForeignKey to User
- HomePageSection has ForeignKey to User (creator)
- Cascade deletion on user removal

## Security Features

### Authentication Security:
- **Password Hashing**: Django PBKDF2 algorithm
- **CSRF Protection**: Token validation on all POST requests
- **SQL Injection Protection**: Django ORM parameterized queries
- **XSS Protection**: Django template auto-escaping

### Access Control:
- **Login Required**: Decorator on all user endpoints
- **User Data Isolation**: Query filtering by request.user
- **Admin Separation**: Staff-only admin panel access

### Configuration Security:
- **Secret Key**: Environment variable (not in code)
- **Debug Mode**: Disabled in production
- **HTTPS Enforcement**: CSRF trusted origins use HTTPS

## Browser Compatibility

### Supported Browsers:
- Chrome/Edge (Chromium): Full support
- Firefox: Full support
- Safari: Full support
- Mobile Safari (iOS): Full support with touch optimization
- Chrome Mobile (Android): Full support

### Required Features:
- CSS Grid support
- Flexbox support
- ES6 JavaScript
- Fetch API
- Drag and Drop API

## Performance Optimization

### Caching:
- **Browser Cache Control**: `Cache-Control: no-cache` headers
- **Static Files**: Long-term browser caching for assets
- **Database Queries**: Optimized with select_related/prefetch_related

### Frontend Optimization:
- **Minimal Dependencies**: Vanilla JavaScript (no frameworks)
- **CSS Grid**: Hardware-accelerated layouts
- **Lazy Loading**: Content loaded on demand

## Integration Support

### Email Integration:
- **Django Email**: Built-in email backend
- **SendGrid**: Optional third-party service
- **SMTP**: Standard protocol support

### Third-Party Services:
- **YouTube**: Video embedding and thumbnails
- **Google OAuth**: Social authentication (configured)
- **Facebook OAuth**: Social authentication (configured)
- **Apple OAuth**: Social authentication (configured)
- **Microsoft OAuth**: Email authentication

## Future Considerations

### Planned Features:
- Data export functionality
- Task categories/tags
- Event reminders/notifications
- Shared shortcuts between users
- Dark mode theme option
- Progressive Web App (PWA) support

### Scalability:
- Database migration to PostgreSQL for production
- Redis caching for session management
- CDN integration for static files
- WebSocket support for real-time updates

## Development Workflow

### Local Development:
```bash
# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Start development server
python manage.py runserver 0.0.0.0:5000
```

### Testing Access:
- **Landing Page**: http://localhost:5000/
- **Dashboard**: http://localhost:5000/dashboard/
- **Admin Panel**: http://localhost:5000/admin-panel/
- **Django Admin**: http://localhost:5000/admin/

## Dependencies

### Core Python Packages:
```
Django==5.0.2
django-allauth
django-cors-headers
django-widget-tweaks
djangorestframework
gunicorn
pyjwt
requests
selenium
sendgrid
whitenoise
```

### Development Tools:
- Python 3.x
- SQLite
- Git version control

## Documentation & Support

### Project Files:
- **SPEC.md**: This technical specification
- **replit.md**: Project summary and user preferences
- **README.md**: Not created (user preference)

### Code Documentation:
- Inline comments for complex logic
- Docstrings for views and models
- Clear function and variable naming

---

**Document Version**: 1.0  
**Last Updated**: November 10, 2025  
**Project Status**: Production Ready  
**Maintained By**: Development Team
