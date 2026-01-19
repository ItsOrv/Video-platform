# Orv Hub - Premium Video Streaming Platform

A modern, responsive video streaming platform built with Django, featuring live streaming capabilities, premium content management, and a professional user interface.

## Overview

Orv Hub is a full-featured video streaming platform designed for delivering premium video content with support for live streaming, video categorization, user authentication, and subscription management. The platform features a responsive design optimized for both desktop and mobile devices.

## Features

### Core Functionality
- **Video Management**: Upload, organize, and stream video content
- **Live Streaming**: Real-time live streaming capabilities
- **User Authentication**: Secure user registration and login system
- **Premium Content**: Support for premium and free content tiers
- **Categories**: Organized content categorization system
- **Search & Filter**: Advanced search and filtering options
- **Responsive Design**: Fully optimized for mobile and desktop devices

### Technical Features
- RESTful API architecture
- Token-based authentication
- Media file management
- Database migrations
- Static file serving
- CSRF protection
- Session management

## Technology Stack

- **Backend**: Django 4.x
- **Database**: SQLite (development) / PostgreSQL (production ready)
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Tailwind CSS
- **Icons**: Font Awesome
- **API**: Django REST Framework
- **Task Queue**: Celery (configured)
- **Cache**: Redis (configured)

## Project Structure

```
Video-platform/
├── accounts/          # User authentication and profile management
├── videos/            # Video content management
├── payments/          # Payment processing
├── categories/        # Category management
├── tags/              # Tagging system
├── moderation/        # Content moderation
├── analytics/         # Analytics and reporting
├── templates/         # HTML templates
├── static/            # Static files (CSS, JS, images)
├── media/             # User uploaded media files
├── video_platform/    # Main project configuration
└── manage.py          # Django management script
```

## Installation

### Prerequisites

- Python 3.8 or higher
- pip
- virtualenv (recommended)

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Video-platform
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Collect static files**
   ```bash
   python manage.py collectstatic
   ```

7. **Run development server**
   ```bash
   python manage.py runserver
   ```

The application will be available at `http://localhost:8000`

## Configuration

### Environment Variables

Create a `.env` file in the project root for environment-specific settings:
