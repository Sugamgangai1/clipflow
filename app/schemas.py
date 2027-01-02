from pydantic import BaseModel, Field

class ContentCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    platform: str
    format: str
    client: str

class ContentResponse(ContentCreate):
    id: str
    status: str