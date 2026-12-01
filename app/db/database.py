from sqlalchemy import create_engine
from sqlalchemy.orm import Session, DeclarativeBase


engine = create_engine("sqlite:///shortener.db", echo=True)

class Base(DeclarativeBase):
    pass

