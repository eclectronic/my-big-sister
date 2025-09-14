# My Big Sister - Personal Life Assistant

## Overview

My Big Sister is a Django-based personal life assistant application that helps users manage their daily tasks, events, and shortcuts. The application features a dashboard-style interface with widgets for task management ("Did I..." tasks), event scheduling ("When is..." events), and quick access shortcuts ("Where is..." links). The system includes user authentication, an admin panel for content management, and both traditional Django views and REST API endpoints.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Backend Architecture
- **Framework**: Django 5.0.1 with Python
- **Database**: SQLite (default Django database)
- **Authentication**: Django Allauth for user management with support for social authentication (Google, Apple, Facebook)
- **API Framework**: Django REST Framework for API endpoints
- **Template Engine**: Django templates with custom styling

### Frontend Architecture
- **Primary UI**: Server-side rendered Django templates with vanilla JavaScript
- **Secondary Frontend**: Angular framework (in frontend directory) - appears to be an additional or alternative interface
- **Styling**: Custom CSS with responsive design and drag-and-drop functionality
- **Interactive Features**: AJAX for dynamic updates, drag-and-drop for task reordering

### Data Models
- **User Model**: Built-in Django User model
- **Task Model**: User tasks with completion status, recurring functionality, and custom ordering
- **Event Model**: Scheduled events with date/time information
- **Shortcut Model**: URL bookmarks with custom ordering
- **HomePageSection**: Admin-managed content sections for announcements, tips, quotes, and YouTube videos
- **WidgetCustomization**: Admin controls for widget appearance and functionality

### Authentication & Authorization
- **User Authentication**: Django Allauth with email/password and social login options
- **Authorization**: Login-required decorators and user-specific data filtering
- **Admin Access**: Staff user permissions for content management panel

### API Structure
- **REST Endpoints**: CRUD operations for tasks via Django REST Framework
- **AJAX Endpoints**: Traditional Django views for real-time updates
- **Data Serialization**: Django REST Framework serializers for API responses

### Admin Panel Features
- **Content Management**: Admins can create announcements, tips, quotes, and embed YouTube videos
- **Widget Customization**: Control over widget titles and descriptions
- **User Content Oversight**: Ability to manage content visible to all users

### Key Architectural Decisions

**Hybrid Frontend Approach**: The application uses both traditional Django templates and Angular, providing flexibility for different user interfaces while maintaining the core Django backend.

**Task Management Design**: Tasks support both one-time and recurring patterns with automatic daily resets for recurring items, addressing common productivity needs.

**Admin-User Content Separation**: Clear distinction between admin-managed content (announcements, tips) and user-specific content (personal tasks, events), allowing for community-style updates while maintaining privacy.

**Responsive Widget System**: Dashboard uses CSS Grid with mobile-responsive design, ensuring usability across devices.

**Drag-and-Drop Functionality**: Custom ordering system for tasks and shortcuts with JavaScript implementation for improved user experience.