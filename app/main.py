from pathlib import Path
TEMPLATES_PATH = Path(__file__).parent / "templates"
STATIC_PATH = Path(__file__).parent / "static"

from fastapi import FastAPI, Request, status, HTTPException
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from http import HTTPStatus


from .schemas import ContentCreate, ContentResponse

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

@app.exception_handler(StarletteHTTPException)
def http_exception_handler(request: Request, exception: StarletteHTTPException):
    message = (
        exception.detail if exception.detail else "An error occurred. Please try again later."
    )
    if request.url.path.startswith('/api/'):
        return JSONResponse(
            status_code=exception.status_code,
            content={"detail": message},
        )
    return templates.TemplateResponse(
        request,
        "error.html",
        {
            "status_code": exception.status_code,
            "error_title":HTTPStatus(exception.status_code).phrase,
            "error_message" : message,
            "back_url" : "get_dashboard",
            "back_label":"Back to Dashboard"
        },
        status_code=exception.status_code
    )

@app.exception_handler(RequestValidationError)
def request_validation_exception_handler(request: Request, exception: RequestValidationError):
    if request.url.path.startswith('/api/'):
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            content={"detail": exception.errors()},
        )
    return templates.TemplateResponse(
        request,
        "error.html",
        {
            "status_code": status.HTTP_422_UNPROCESSABLE_CONTENT,
            "error_title":HTTPStatus(status.HTTP_422_UNPROCESSABLE_CONTENT).phrase,
            "error_message" : "Invalid request. Please check your input and try again",
            "back_url" : "get_dashboard",
            "back_label":"Back to Dashboard"
        },
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT
    )

@app.get("/")
def home():
    return {
            "name": "Clipflow",
            "description": "A content operations management system",
            "status": "initial stage"}

@app.get("/api/content", response_model=list[ContentResponse])
def get_content_records():
    return content_records

@app.get("/dashboard", include_in_schema=False)
def get_dashboard(request: Request):
    return templates.TemplateResponse(request, "dashboard.html", {
        "app_name": "Clipflow",
        "description": "A content operations management system",
        "status": "initial stage",
        "records": content_records
        }
    )

@app.get("/api/content/{content_id}", response_model=ContentResponse)
def get_content_using_id(content_id: str):
    for record in content_records:
        if record["id"] == content_id:
            return record
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Content Not Found")

@app.get("/content/{content_id}", name="content_detail", include_in_schema=False)
def get_content_detail(request: Request, content_id: str):
    for record in content_records:
        if record["id"] == content_id:
            return templates.TemplateResponse(request, "content_detail.html", {"record": record})
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Content Not Found")


@app.post("/api/content", response_model=ContentResponse)
def add_content(content: ContentCreate):
    new_id = "cnt_" + str(101+len(content_records))
    new_content = {
        "id": new_id,
        "title": content.title,
        "platform": content.platform,
        "format": content.format,
        "status": "Draft",
        "client": content.client,
    }
    content_records.append(new_content)
    return new_content