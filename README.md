# ClipFlow

A content operations management system built with FastAPI, designed around the workflow of a creative agency.

ClipFlow is an evolving learning project developed alongside Corey Schafer's FastAPI course. It is being built incrementally as new backend concepts are introduced.

## Current Features

- FastAPI application with JSON endpoints.
- Content retrieval through path parameters.
- Dynamic dashboard rendered using Jinja2.
- Individual content detail pages.
- Jinja2 loops and conditionals for dynamic content rendering.
- Shared HTML layout using template inheritance.
- Static CSS file serving through FastAPI.
- Light and dark theme switching with saved browser preference.
- Custom HTTP exception handling.
- Custom request validation exception handling.
- Different JSON and HTML error responses for API and browser requests.
- Pydantic schemas for request and response validation.
- Field constraints for incoming content data.
- Content creation through POST /api/content.
- Backend-generated content IDs and default content status.
- Response models for consistent API output.

## Project Structure

```text
clipflow/
├── app/
│   ├── main.py
│   ├── templates/
│   │   ├── base.html
│   │   ├── dashboard.html
│   │   ├── content_detail.html
│   │   └── error.html
│   └── static/
│       └── css/
│           └── style.css
├── docs/
│   ├── architecture/
│   │   └── project-overview.md
│   ├── learning-log/
│   │   ├── video-01.md
│   │   ├── video-02.md
│   │   └── video-03.md
│   └── progress.md
├── .gitignore
├── README.md
└── requirements.txt
```

## Technology Stack

- Python
- FastAPI
- Uvicorn
- Jinja2
- HTML
- CSS
- JavaScript

## Current Development Status

**Completed:** Videos 1–4 — FastAPI fundamentals, Jinja2 frontend integration, path parameters, exception handling, Pydantic schemas, and request/response validation.

**Next:** Video 5 — Upcoming.

## Learning Approach

The project is developed through practical implementation rather than simply following tutorial code.

Each milestone introduces concepts progressively, with emphasis on understanding, implementation, testing, and maintainable project structure.

## Future Direction

The long-term goal is to evolve ClipFlow into a more complete content operations management system, introducing database persistence, content management operations, authentication, and other backend capabilities as the course progresses.