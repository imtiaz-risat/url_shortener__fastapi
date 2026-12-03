from fastapi import APIRouter, Depends
from sqlalchemy import select
from app.db.database import get_db
from app.services.validate_url import validate
from app.models.shorturl import ShortURL
from app.schemas.urls import ShortUrl
from app.services.hashing import short_hash
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter(prefix="/shorten")

BASE_URL = "shortnd.xyz/"

@router.post("/")
async def shorten(long_url: str, session: AsyncSession = Depends(get_db)):

    long_url = await validate(long_url)

    query = select(ShortURL).where(ShortURL.long_url==long_url)
    results = await session.scalars(query)
    exists = results.first()

    if exists:
        return ShortUrl(short_url=exists.short_url, message="Existing url found")

    short_code = short_hash(long_url)
    short_url = BASE_URL + short_code
    item = ShortURL(short_url=short_url, long_url=long_url)
    session.add(item)
    await session.commit()

    return ShortUrl(short_url=short_url)
