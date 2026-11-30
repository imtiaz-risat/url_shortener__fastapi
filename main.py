from fastapi import FastAPI
from sqlalchemy import create_engine, String, select
from sqlalchemy.orm import Session, DeclarativeBase, Mapped, mapped_column

import hashlib



app = FastAPI()

engine = create_engine("sqlite:///shortener.db", echo=True)

class Base(DeclarativeBase):
    pass

class ShortURL(Base):
    __tablename__="shorturls"

    id: Mapped[int] = mapped_column(primary_key=True)
    short_url: Mapped[str] = mapped_column(String)
    long_url: Mapped[str] = mapped_column(String)

Base.metadata.create_all(bind=engine)

@app.post("/shorten")
def shorten(long_url: str):

    # validate the long_url, check for existing url


    # create the short code
    short_code = hash(long_url)
    
    # use a alphanumeric hashing formula/library
    # fx = hashlib.sha256()
    # encoded_url = long_url.encode()
    # short_code = hashlib.sha256(encoded_url).hexdigest()
    # short_code = short_code[:7]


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
    # short = String(short_url)
    # find the long url against the short url
    with Session(engine) as session:

        # print(type(short_url))
        # print(type(ShortURL.short_url))
        query = select(ShortURL.long_url).where(ShortURL.short_url == short_url)

        long_url = session.scalars(query).first()

        if long_url:
            return { "long_url":long_url }
    
    return {"message":"Url not Found"}
