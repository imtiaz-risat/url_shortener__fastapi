from fastapi import FastAPI
from app.db.database import engine, Base
from app.routers import shortener, redirect
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    await engine.dispose()

app = FastAPI(lifespan=lifespan)

app.include_router(shortener.router)
app.include_router(redirect.router)
