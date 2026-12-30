# ClipFlow — Project Overview

## Purpose

ClipFlow is a content operations management system
designed around the workflow of a creative agency.

It will help organize content from initial ideas
through editing, review and completion.

## Initial Application Scope

Based on the first two course videos:

- FastAPI application
- JSON endpoints
- HTML responses
- Jinja2 template rendering
- Static frontend resources

## Development Principle

The application will evolve incrementally as new
backend concepts are introduced in the course.

Advanced features will be added only when their
underlying concepts have been learned.

## Current Implementation
 - Application entry point: app/main.py
 - Application framework: FastAPI
 - Server: Uvicorn
 - Data source: Static Python list of dictionaries
 - GET /: Application information
 - Get /api/contents: Content records

## Frontend Integration
ClipFlow uses Jinja2 for server-rendered HTML templates.

### Template Structure
- `base.html` — Shared HTML layout.
- `dashboard.html` — Dashboard content extending the base template.

### Static Files
- Static assets are stored in `app/static/`.
- CSS is served through FastAPI's StaticFiles mount at `/static`.
- Dashboard styling is defined in `app/static/css/style.css`.

### Data Rendering
- Python supplies content records to Jinja2.
- Jinja2 loops render individual content cards.
- Conditional statements assign status-specific CSS classes.