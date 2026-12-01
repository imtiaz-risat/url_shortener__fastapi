from fastapi import APIRouter
from sqlalchemy import select
from app.db.database import Session
from app.models.shorturl import ShortURL
from app.services.hashing import short_hash

router = APIRouter(prefix="/shorten")

@router.post("/")
def shorten(long_url: str):

    # TODO: validate the long_url
    
    short_code = short_hash(long_url)

    with Session() as session:
        query = select(ShortURL).where(ShortURL.long_url==long_url)
        exists = session.scalars(query).first()

        if exists:
            return {"short_code": exists.short_url, "message":"Exisiting url found"}

        item = ShortURL(short_url=short_code, long_url=long_url)
        session.add(item)
        session.commit()

    return { "short_code": short_code }