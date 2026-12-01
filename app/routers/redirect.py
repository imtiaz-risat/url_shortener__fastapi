from fastapi import APIRouter
from sqlalchemy import select
from app.db.database import Session
from app.models.shorturl import ShortURL
from app.schemas.urls import RedirectUrl


router = APIRouter(prefix="/redirect")

@router.get("/")
def redirect(short_url: str):
    # find the long url against the short url
    with Session() as session:
        query = select(ShortURL.long_url).where(ShortURL.short_url == short_url)

        long_url = session.scalars(query).first()

        if long_url:
            return RedirectUrl(url=long_url)
    
    return RedirectUrl(message="Url doesn't exists")