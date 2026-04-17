# GEMINI.md - Project Context

## Project Overview
**Name:** 旅游景点预约系统 (Tourist Attraction Booking System)
**Type:** Django Web Application
**Purpose:** A comprehensive system for booking tourist attractions, featuring user management, attraction browsing, booking management, reviews, and a dedicated admin dashboard.
**Architecture:** Django MVT (Model-View-Template) pattern.

## Tech Stack
*   **Language:** Python 3.8+
*   **Framework:** Django 5.2.8
*   **Database:** MySQL 8.0+ (Default), SQLite (Fallback/Dev)
*   **Frontend:** Django Templates, Bootstrap 5.1.3, Font Awesome 6.0.0, Vanilla JS
*   **Key Libraries:** `Pillow` (Image processing), `mysqlclient` (MySQL driver), `requests`

## Project Structure
The project is rooted in `tourist_booking_system/`.

```text
tourist_booking_system/
├── manage.py                   # Django management script
├── tourist_booking_system/     # Project configuration (settings, urls, wsgi/asgi)
├── accounts/                   # User authentication & profiles
├── attractions/                # Attraction management & display
├── bookings/                   # Booking logic & management
├── reviews/                    # Review & rating system
├── search/                     # Search functionality
├── admin_dashboard/            # Custom admin interface (separate from Django admin)
├── templates/                  # Global HTML templates
├── static/                     # CSS, JS, Images
└── media/                      # User-uploaded content (avatars, attraction images)
```

## Getting Started

### Prerequisites
*   Python 3.8+
*   MySQL Server (if using MySQL configuration)

### Installation
1.  **Clone/Navigate:**
    ```bash
    cd tourist_booking_system
    ```
2.  **Virtual Environment:**
    ```bash
    python -m venv .venv
    # Windows
    .venv\Scripts\activate
    # Linux/Mac
    source .venv/bin/activate
    ```
3.  **Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
4.  **Database Setup:**
    *   Ensure MySQL is running and a database named `tourist_booking_db` exists (check `settings.py` for credentials).
    *   Run migrations:
        ```bash
        python manage.py makemigrations
        python manage.py migrate
        ```
5.  **Create Admin:**
    ```bash
    python manage.py createsuperuser
    ```

### Running the Application
*   **Development Server:**
    ```bash
    python manage.py runserver
    ```
    Access at `http://localhost:8000`.

## Key Commands

| Action | Command |
| :--- | :--- |
| **Run Server** | `python manage.py runserver` |
| **Make Migrations** | `python manage.py makemigrations` |
| **Apply Migrations** | `python manage.py migrate` |
| **Create Superuser** | `python manage.py createsuperuser` |
| **Run Tests** | `python manage.py test` |
| **Check System** | `python manage.py check` |
| **Shell** | `python manage.py shell` |

## Development Guidelines
*   **Conventions:** Follow standard PEP 8 style for Python code.
*   **Templates:** Use Django Template Language (DTL). Base templates are in `templates/base.html`.
*   **Static Files:** Place app-specific static files in `static/` or app-specific static folders.
*   **Media:** All user-uploaded content goes to `media/`.
*   **API:** If building REST endpoints, follow the patterns in `admin_dashboard/views_rest.py` or existing view logic.
*   **Testing:** Write tests in `tests.py` within each app.

## Documentation
*   `README.md`: General project info.
*   `API接口文档.md`: API documentation.
*   `前后端接口对应文档.md`: Frontend-Backend interface mapping.
*   `景点图片更换指南.md`: Guide for managing attraction images.
