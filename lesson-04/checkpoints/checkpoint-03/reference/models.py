from pydantic import BaseModel, HttpUrl
from typing import Optional


class BookmarkCreate(BaseModel):
    url: HttpUrl
    title: str
    tags: Optional[list[str]] = []
    notes: Optional[str] = None

    model_config = {"str_min_length": 1}


class BookmarkResponse(BaseModel):
    id: int
    url: str
    title: str
    tags: list[str]
    notes: Optional[str]
    created_at: str
