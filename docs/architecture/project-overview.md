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

- Application entry point: `app/main.py`
- Application framework: FastAPI
- Server: Uvicorn
- Data source: Static Python list of dictionaries

### API Routes

| Method | Route | Purpose |
|---|---|---|
| GET | `/` | Application information |
| GET | `/api/content` | Retrieve all content records |
| GET | `/api/content/{content_id}` | Retrieve an individual content record |

### Browser Routes

| Method | Route | Purpose |
|---|---|---|
| GET | `/dashboard` | Display the content dashboard |
| GET | `/content/{content_id}` | Display individual content details |

## Frontend Integration

ClipFlow uses Jinja2 for server-rendered HTML templates.

### Template Structure

- `base.html` — Shared HTML layout, navigation, and theme toggle.
- `dashboard.html` — Dashboard content extending the base template.
- `content_detail.html` — Displays details of an individual content record.
- `error.html` — Reusable HTML error page extending the base template.

### Static Files

- Static assets are stored in `app/static/`.
- CSS is served through FastAPI's `StaticFiles` mount at `/static`.
- Dashboard and detail-page styling is defined in `app/static/css/style.css`.
- Light and dark themes are supported through CSS classes.
- JavaScript handles theme switching and `localStorage` preserves the selected preference.

### Data Rendering

- Python supplies content records to Jinja2.
- Jinja2 loops render individual content cards.
- Conditional statements assign status-specific CSS classes.
- Dashboard content titles link to their corresponding detail pages.

## Validation and Error Handling

### Path Parameters

- Dynamic path parameters identify individual content records.
- Python type hints allow FastAPI to validate parameter types.
- Missing content records raise HTTP 404 exceptions.

### Custom Exception Handlers

ClipFlow has two custom exception handlers:

**HTTP exception handler**
- Handles `StarletteHTTPException`.
- Returns JSON error responses for API routes.
- Renders the HTML error template for browser-facing routes.
- Preserves the original HTTP status code.

**Request validation exception handler**
- Handles `RequestValidationError`.
- Returns structured validation details for API requests.
- Displays a user-friendly HTML error page for browser requests.
- Uses HTTP 422 for invalid request parameters.

## Current Architecture Limitations

- Content records are stored in an in-memory Python list.
- No database persistence has been implemented.
- Pydantic request and response models have not yet been introduced.
- Content creation, editing, and deletion are not yet implemented.

These features will be introduced as the relevant course concepts are covered.