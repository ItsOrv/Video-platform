# Orv Hub - Video Streaming Platform

A comprehensive video streaming platform built with Django, featuring content management, user subscriptions, payment processing, and analytics.

## Overview

Orv Hub is a full-featured video streaming platform designed for delivering premium and free video content. The platform includes live streaming capabilities, user authentication, subscription management, content moderation, and comprehensive analytics.

## Features

### Content Management
- Video upload and streaming with thumbnail support
- Live streaming capabilities
- Video categorization and tagging system
- Playlist creation and management
- Premium and free content tiers
- Video pricing and purchase system
- Featured content management
- Watch history tracking
- Video duration and metadata management

### User Management
- Custom user authentication system
- User profiles with avatar and bio
- User following system
- Watch history and favorites
- Comment system with nested replies
- Like and dislike functionality for videos and comments

### Subscription & Payments
- Subscription plans (monthly and yearly)
- Individual video purchases
- Payment processing integration
- Payment history tracking
- Subscription expiry management
- Transaction management

### Content Organization
- Category-based organization
- Tag system for content discovery
- Advanced search and filtering
- Trending content
- Browse by category

### Platform Features
- Content moderation and reporting system
- Analytics dashboard for users, videos, and platform
- RESTful API with token authentication
- Responsive design for mobile and desktop
- DRM support for secure video streaming

## Technology Stack

### Backend
- Django 4.x
- Django REST Framework
- Celery for background tasks
- Redis for caching and task queue

### Database
- SQLite (development)
- PostgreSQL ready (production)

### Frontend
- HTML5, CSS3, JavaScript
- Responsive design

### Infrastructure
- Docker and Docker Compose support
- Gunicorn for production deployment
- WhiteNoise for static file serving
- AWS S3 ready for media storage

## Project Structure

```
Video-platform/
├── accounts/          # User authentication and profile management
├── videos/            # Video content management and streaming
├── payments/          # Payment processing and subscriptions
├── categories/        # Category management
├── tags/              # Tagging system
├── moderation/        # Content moderation and reporting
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
- Redis (for Celery and caching)
- PostgreSQL (optional, for production)

### Setup Instructions

1. Clone the repository
   ```bash
   git clone <repository-url>
   cd Video-platform
   ```

2. Create and activate virtual environment
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

4. Configure environment variables
   Create a `.env` file in the project root:
   ```env
   SECRET_KEY=your-secret-key-here
   DEBUG=True
   ALLOWED_HOSTS=localhost,127.0.0.1
   DATABASE_URL=sqlite:///db.sqlite3
   CELERY_BROKER_URL=redis://localhost:6379/0
   EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
   PAYMENT_GATEWAY_KEY=your-payment-gateway-key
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

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=sqlite:///db.sqlite3
```

### Database Configuration

The project is configured to use SQLite by default for development. For production, update the database settings in `video_platform/settings.py` to use PostgreSQL or your preferred database.

## API Endpoints

The platform includes REST API endpoints for:

- User authentication (`/api/auth/`)
- Video management (`/api/videos/`)
- Category listing (`/api/categories/`)
- Payment processing (`/api/payments/`)

API documentation is available when running the development server.

## Development

### Running Tests

```bash
python manage.py test
```

### Code Style

Follow PEP 8 guidelines for Python code. Use Django's coding style for templates and views.

### Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## Deployment

### Production Checklist

- [ ] Set `DEBUG = False` in settings
- [ ] Configure proper `ALLOWED_HOSTS`
- [ ] Set up production database (PostgreSQL recommended)
- [ ] Configure static file serving (WhiteNoise or CDN)
- [ ] Set up media file storage (AWS S3 or similar)
- [ ] Configure email backend
- [ ] Set up SSL/HTTPS
- [ ] Configure Celery and Redis for background tasks
- [ ] Set up monitoring and logging

### Recommended Production Stack

- **Web Server**: Gunicorn or uWSGI
- **Reverse Proxy**: Nginx
- **Database**: PostgreSQL
- **Cache**: Redis
- **Media Storage**: AWS S3 or similar
- **Task Queue**: Celery with Redis broker

## Security

- CSRF protection enabled
- XSS protection
- SQL injection protection (Django ORM)
- Secure password hashing
- Session security
- Content Security Policy ready

## License

This project is proprietary software. All rights reserved.

## Support

For issues, questions, or contributions, please contact the development team.

## Changelog

### Version 1.0.0
- Initial release
- Core video streaming functionality
- User authentication system
- Responsive UI/UX design
- Mobile optimization
- Live streaming support
- Premium content management
