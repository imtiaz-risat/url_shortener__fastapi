from app.schemas.urls import ShortUrl
from app.models.shorturl import ShortURL
from app.services.hashing import short_hash
from sqlalchemy.ext.asyncio import AsyncSession
from app.config import settings

async def createNewShortUrl(long_url: str, session: AsyncSession) -> ShortUrl:
    short_code = short_hash(long_url)
    
    short_url = settings.base_url + short_code
    item = ShortURL(short_url=short_url, long_url=long_url)
    session.add(item)
    await session.commit() 
    
    return ShortUrl(short_url=item.short_url, message="Short url created")
