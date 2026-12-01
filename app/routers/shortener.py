from fastapi import APIRouter
from sqlalchemy import select
from app.db.database import Session
from app.models.shorturl import ShortURL
import hashlib

router = APIRouter(prefix="/shorten")

@router.post("/")
def shorten(long_url: str):

    # validate the long_url, check for existing url
    
        
    # use a alphanumeric hashing formula/library
    encoded_url = long_url.encode()
    short_code = hashlib.sha256(encoded_url).hexdigest()
    short_code = short_code[:7]

    print(f"{type(short_code)}: {short_code}\n\n")

    with Session() as session:
        query = select(ShortURL).where(ShortURL.long_url==long_url)
        exists = session.scalars(query).first()

        if exists:
            return {"short_code": exists.short_url, "message":"Exisiting url found"}

        item = ShortURL(short_url=short_code, long_url=long_url)
        session.add(item)
        session.commit()

    return { "short_code": short_code }