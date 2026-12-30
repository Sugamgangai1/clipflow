from fastapi import FastAPI

app = FastAPI(
    title="Clipflow",
    description="A content operations management system"
)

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