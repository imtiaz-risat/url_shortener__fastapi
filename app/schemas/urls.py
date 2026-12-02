from pydantic import BaseModel

class ShortUrl(BaseModel):
    short_url: str
    message: str | None = None

class RedirectUrl(BaseModel):
    url: str | None = None
    message: str | None = None
