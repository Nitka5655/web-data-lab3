# DataFlow System

## Overview

DataFlow System is a modern data management platform built with Flask. It provides a web-based interface for managing data records with user authentication, CRUD operations, and a clean Russian-language UI. The application features a dashboard for data management, user registration/login functionality, and uses Bootstrap 5 for responsive design.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Backend Framework
- **Flask** serves as the web framework
- Currently uses in-memory data storage (Python list) for demonstration purposes
- Designed with routes for authentication (`/auth/login`, `/auth/register`) and data management (`/items/create`, `/items/{id}/edit`, `/items/{id}/delete`, `/dashboard`)

### Frontend Architecture
- **Jinja2 templating** with base template inheritance pattern
- **Bootstrap 5** for responsive UI components and styling
- **Bootstrap Icons** for iconography
- Custom CSS in `static/css/style.css` with CSS custom properties for theming
- Client-side JavaScript in `static/js/app.js` for form validation and UI interactions

### Authentication Design
- Dependencies include `flask-login`, `bcrypt`, `flask-wtf`, and `wtforms` for authentication implementation
- Supabase client library is included, suggesting planned integration with Supabase Auth
- Form-based login/registration with email and password

### Data Model
Current in-memory data structure uses dictionaries with fields:
- `id`, `title`, `description`, `category`, `priority`, `created_at`, `updated_at`

### Template Structure
- `templates/base.html` - Base layout with navigation and styling
- `templates/index.html` - Landing page with hero section
- `templates/auth/` - Login and registration forms
- `templates/dashboard/` - CRUD interface (index, create, edit views)

## External Dependencies

### Python Packages
- **Flask** - Web framework
- **python-dotenv** - Environment variable management
- **supabase** - Supabase client (planned database/auth integration)
- **bcrypt** - Password hashing
- **flask-login** - User session management
- **flask-wtf** / **wtforms** - Form handling and validation
- **psycopg2-binary** - PostgreSQL adapter (indicates planned PostgreSQL/Supabase database)

### Frontend CDN Resources
- Bootstrap 5.3.0 CSS/JS
- Bootstrap Icons 1.10.0

### Planned Integrations
- **Supabase** - The presence of the supabase package and psycopg2-binary suggests the application is designed to connect to Supabase for database storage and potentially authentication, replacing the current in-memory storage