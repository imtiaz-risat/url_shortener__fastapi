from fastapi import APIRouter, Depends
from app.db.database import get_db
from app.services.getRedirectUrl import getRedirectUrl
from app.schemas.urls import RedirectUrl
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter(prefix="/redirect")

@router.get("/", response_model= RedirectUrl)
async def redirect(short_url: str, session: AsyncSession = Depends(get_db)):
    redirectUrl = await getRedirectUrl(short_url, session)
    return redirectUrl
