from sqlalchemy import select
from app.models.shorturl import ShortURL
from app.schemas.urls import RedirectUrl
from sqlalchemy.ext.asyncio import AsyncSession

async def getRedirectUrl(short_url: str, session: AsyncSession) -> RedirectUrl:
    query = select(ShortURL.long_url).where(ShortURL.short_url == short_url)

    long_url = await session.scalars(query)
    exists = long_url.first()

    if exists:
        return RedirectUrl(url=exists)
    
    return RedirectUrl(message="Url doesn't exists")
