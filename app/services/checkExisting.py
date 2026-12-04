from sqlalchemy import select
from app.models.shorturl import ShortURL
from app.schemas.urls import ShortUrl
from sqlalchemy.ext.asyncio import AsyncSession

async def checkExisting(long_url: str, session: AsyncSession) -> ShortUrl | None:
    query = select(ShortURL).where(ShortURL.long_url==long_url)
    results = await session.scalars(query)
    exists = results.first()

    if exists:
        return ShortUrl(short_url=exists.short_url, message="Existing url found")

    return None
