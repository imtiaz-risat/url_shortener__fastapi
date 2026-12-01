from fastapi import FastAPI
from app.db.database import engine, Base
from app.routers import shortener, redirect


app = FastAPI()

app.include_router(shortener.router)
app.include_router(redirect.router)

Base.metadata.create_all(bind=engine)
