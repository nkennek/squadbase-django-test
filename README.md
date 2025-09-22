# Django Dashboard Starter

A modern, responsive business dashboard built with Django and HTMX. Perfect for building real-time admin interfaces and business intelligence dashboards with dynamic content updates.

## Deploy

Click the button to clone this repository and deploy it on Squadbase.

[![Deploy to Squadbase](https://app.squadbase.dev/button.svg)](https://app.squadbase.dev/new/clone?repository-url=https://github.com/squadbase/squadbase-starters/tree/main/dashboard/django)

## Features

- **Real-time Updates**: HTMX-powered dynamic content updates without page reloads
- **Interactive Charts**: Chart.js integration for data visualization
- **Responsive Design**: Mobile-first responsive layout with custom CSS
- **Multi-page Navigation**: Dashboard overview and orders management pages
- **Data Export**: CSV and JSON export functionality for order data
- **Modern UI**: Clean, professional interface with activity feeds and performance metrics
- **Ready for Squadbase**: Deploy with built-in authentication and access control
- **AI-Ready**: Designed for easy customization with Claude Code

## Quick Start

### Prerequisites

- Python 3.12 or higher
- [uv](https://docs.astral.sh/uv/) package manager

### Installation

1. **Fork this repository** to your GitHub account
2. **Clone your fork** to your local machine:

   ```bash
   git clone https://github.com/YOUR_USERNAME/django-dashboard-starter.git
   cd django-dashboard-starter/django
   ```

3. **Install dependencies**:

   ```bash
   uv sync
   ```

4. **Start the development server**:

   ```bash
   uv run python manage.py runserver
   ```

5. **Open your browser** to `http://localhost:8000` to see your dashboard!

## Project Structure

```
django-dashboard-starter/
├── manage.py                           # Django management script
├── dashboard_project/                  # Main project configuration
│   ├── __init__.py
│   ├── settings.py                     # Django settings
│   ├── urls.py                         # Main URL configuration
│   ├── wsgi.py                         # WSGI configuration
│   └── asgi.py                         # ASGI configuration
├── dashboard/                          # Dashboard application
│   ├── __init__.py
│   ├── views.py                        # View functions and business logic
│   ├── urls.py                         # App URL patterns
│   ├── models.py                       # Database models
│   ├── admin.py                        # Django admin configuration
│   └── templates/dashboard/            # HTML templates
│       ├── base.html                   # Base template with layout
│       ├── index.html                  # Dashboard overview page
│       ├── orders.html                 # Orders management page
│       └── partials/                   # HTMX partial templates
│           ├── overview_section.html
│           ├── chart.html
│           ├── activities.html
│           └── orders_*.html
├── pyproject.toml                      # Python dependencies
└── README.md                           # This file
```

## How to customize

1. **Modify dashboard data**: Edit the functions in `dashboard/views.py` to connect to your real data sources instead of using mock data. Replace `get_stats()`, `get_chart_data()`, and other data functions with your actual database queries or API calls.

2. **Add new dashboard widgets**: Create new view functions in `views.py` and corresponding templates in `templates/dashboard/partials/`. Use HTMX attributes to make them interactive.

3. **Customize the design**: The templates use custom CSS defined in `base.html`. Modify the CSS styles and HTML templates in `templates/dashboard/` to change the layout, colors, or add new components.

4. **Add new pages**: Create new view functions in `views.py`, add URL patterns in `urls.py`, and create corresponding templates. Follow the existing pattern for HTMX integration.

5. **Connect to a database**: Replace the mock data with real data sources. You can integrate with APIs, external databases, or add Django models as needed for your use case.

6. **Live coding with Claude Code**: This template is optimized for pair programming with [Claude Code](https://claude.ai/code). You can ask Claude Code to add new dashboard features, integrate with APIs, or enhance the UI. For example:
   - "Add a new widget showing user growth metrics"
   - "Create a settings page with user preferences"
   - "Integrate with a real database and add CRUD operations"
   - "Add authentication and user management"

## Stack

- **Django 5.2** - Python web framework with built-in admin and ORM
- **HTMX** - Dynamic HTML updates without JavaScript frameworks
- **Chart.js** - Interactive charts and data visualization
- **Custom CSS** - Responsive design with custom CSS styling
- **Mock Data** - Sample data generation (no database dependency)
- **Claude Code** - AI-assisted development

## Learning Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [HTMX Documentation](https://htmx.org/docs/)
- [Chart.js Documentation](https://www.chartjs.org/docs/)
- [CSS Grid and Flexbox Guide](https://css-tricks.com/snippets/css/complete-guide-grid/)