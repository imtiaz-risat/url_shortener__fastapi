from fastapi import FastAPI
from sqlalchemy import String, select
from sqlalchemy.orm import Session, Mapped, mapped_column
from app.db.database import engine, Base
import hashlib


app = FastAPI()


class ShortURL(Base):
    __tablename__="shorturls"

    id: Mapped[int] = mapped_column(primary_key=True)
    short_url: Mapped[str] = mapped_column(String)
    long_url: Mapped[str] = mapped_column(String)

Base.metadata.create_all(bind=engine)

@app.post("/shorten")
def shorten(long_url: str):

    # validate the long_url, check for existing url
    
        
    # use a alphanumeric hashing formula/library
    encoded_url = long_url.encode()
    short_code = hashlib.sha256(encoded_url).hexdigest()
    short_code = short_code[:7]

    print(f"{type(short_code)}: {short_code}\n\n")

    with Session(engine) as session:
        query = select(ShortURL).where(ShortURL.long_url==long_url)
        exists = session.scalars(query).first()

        if exists:
            return {"short_code": exists.short_url, "message":"Exisiting url found"}

        item = ShortURL(short_url=short_code, long_url=long_url)
        session.add(item)
        session.commit()

    return { "short_code": short_code }

@app.get("/redirect")
def redirect(short_url: str):
    # find the long url against the short url
    with Session(engine) as session:
        query = select(ShortURL.long_url).where(ShortURL.short_url == short_url)

        long_url = session.scalars(query).first()

        if long_url:
            return { "long_url":long_url }
    
    return {"message":"Url not Found"}
