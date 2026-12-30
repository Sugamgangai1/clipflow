from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

from pathlib import Path
TEMPLATES_PATH = Path(__file__).parent / "templates"
STATIC_PATH = Path(__file__).parent / "static"

app = FastAPI(
    title="Clipflow",
    description="A content operations management system"
)

templates = Jinja2Templates(directory=TEMPLATES_PATH)

app.mount("/static", StaticFiles(directory=STATIC_PATH), name="static")

content_records = [
    {
        "id": "cnt_101",
        "title": "Postgres Indexing Checklist for FastAPI Teams",
        "platform": "YouTube",
        "format": "Short-form video",
        "status": "Draft",
        "client": "Northstar Cloud",
    },
    {
        "id": "cnt_102",
        "title": "Zero-Downtime Alembic Migrations Guide",
        "platform": "Substack",
        "format": "Newsletter essay",
        "status": "In Review",
        "client": "Ledgerly",
    },
    {
        "id": "cnt_103",
        "title": "Why JWT Signature Verification Still Fails",
        "platform": "LinkedIn",
        "format": "Carousel",
        "status": "Scheduled",
        "client": "Harbor Security",
    },
    {
        "id": "cnt_104",
        "title": "Connection Pooling Benchmarks: Psycopg vs SQLAlchemy",
        "platform": "GitHub / Blog",
        "format": "Technical tutorial",
        "status": "Published",
        "client": "Kestrel Systems",
    },
]

@app.get("/")
def home():
    return {
            "name": "Clipflow",
            "description": "A content operations management system",
            "status": "initial stage"}

@app.get("/api/content")
def get_content_records():
    return content_records

@app.get("/dashboard", include_in_schema=False)
def get_dashboard(request: Request):
    return templates.TemplateResponse(request, "dashboard.html", {
        "app_name": "Clipflow",
        "description": "A content operations management system",
        "status": "initial stage",
        "records": content_records}
    )