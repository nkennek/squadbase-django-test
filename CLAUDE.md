# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Django-based business dashboard application that provides real-time data visualization and management interfaces. The project uses Django 5.2 with HTMX for dynamic content updates, Chart.js for data visualization, and Tailwind CSS for styling.

## Architecture

- **Main Project**: `dashboard_project/` - Django project configuration with settings, URLs, and WSGI/ASGI setup
- **Dashboard App**: `dashboard/` - Main application containing views, templates, and business logic
- **Templates**: `dashboard/templates/dashboard/` - HTML templates with base layout and HTMX partials
- **Static Assets**: Uses CDN links for HTMX and Chart.js, custom CSS embedded in templates
- **Dependencies**: Managed via `pyproject.toml` using uv as the package manager

## Key Components

- **Views (`dashboard/views.py`)**: Contains all view functions with mock data generation for:
  - Dashboard overview with stats, charts, and activities
  - Orders management with filtering and export functionality
  - HTMX endpoints for dynamic content updates
- **Templates**:
  - `base.html`: Main layout with navigation and HTMX setup
  - `index.html`: Dashboard overview page
  - `orders.html`: Orders management page
  - `partials/`: HTMX partial templates for dynamic updates
- **URL Configuration**:
  - `dashboard_project/urls.py`: Main project URLs
  - `dashboard/urls.py`: App-specific URL patterns
- **Mock Data**: All data is currently generated via Python functions (no database models used yet)

## Development Commands

### Setup and Installation
```bash
# Install dependencies
uv sync
```

### Running the Application
```bash
# Start Django development server
uv run python manage.py runserver
```

### Package Management
```bash
# Add new dependency
uv add package-name

# Update dependencies
uv sync
```

## Development Notes

- The application uses Python >=3.12 as specified in pyproject.toml
- All styling is done with custom CSS embedded in the base template
- HTMX is integrated for dynamic content updates without page reloads
- Chart.js is used for data visualizations with dynamic data updates
- All data is mock data generated in Python functions
- CSRF protection is enabled (Django default)
- Debug mode is enabled for development
- No testing framework is currently configured
- No linting or formatting tools are configured in the project
- Static files are served via Django's development server
- Templates follow Django conventions with block inheritance

## HTMX Integration

- Uses `HX-Request` header detection for HTMX requests
- Partial templates in `partials/` directory for dynamic content
- Common HTMX patterns:
  - `hx-get` for fetching updated content
  - `hx-target` for specifying update targets
  - `hx-swap` for controlling content replacement
  - `hx-trigger` for event-based updates

## Extending the Application

When adding new features:
1. Add view functions to `dashboard/views.py`
2. Create corresponding URL patterns in `dashboard/urls.py`
3. Create templates in `templates/dashboard/`
4. Use HTMX for dynamic interactions
5. Follow existing patterns for data structure and styling