from fastapi import APIRouter, Depends
from sqlalchemy import select
from app.db.database import get_db
from app.models.shorturl import ShortURL
from app.schemas.urls import RedirectUrl
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter(prefix="/redirect")

@router.get("/")
async def redirect(short_url: str, session: AsyncSession = Depends(get_db)):
    # find the long url against the short url
    query = select(ShortURL.long_url).where(ShortURL.short_url == short_url)

    long_url = await session.scalars(query)
    exists = long_url.first()

    if exists:
        return RedirectUrl(url=exists)
    
    return RedirectUrl(message="Url doesn't exists")
