from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase


engine = create_engine("sqlite:///shortener.db", echo=True)

Session = sessionmaker(engine)

class Base(DeclarativeBase):
    pass
