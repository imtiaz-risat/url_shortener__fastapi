from fastapi import APIRouter, Depends
from app.db.database import get_db
from app.services.validate_url import validate
from app.services.checkExisting import checkExisting
from app.services.createNewShortUrl import createNewShortUrl
from app.schemas.urls import ShortUrl
from sqlalchemy.ext.asyncio import AsyncSession


router = APIRouter(prefix="/shorten")

@router.post("/", response_model=ShortUrl)
async def shorten(long_url: str, session: AsyncSession = Depends(get_db)):

    long_url = await validate(long_url)

    exists = await checkExisting(long_url, session)
    if exists:
        return exists

    new = await createNewShortUrl(long_url, session)
    return new
