from datetime import datetime

from pydantic import BaseModel, HttpUrl


class ShortenRequest(BaseModel):
    url: HttpUrl


class ShortenResponse(BaseModel):
    short_url: str
    code: str


class LinkStats(BaseModel):
    code: str
    url: str
    clicks: int
    created_at: datetime
