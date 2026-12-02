from fastapi import FastAPI
from app.db.database import engine, Base
from app.routers import shortener, redirect
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as session:
        await session.run_sync(Base.metadata.create_all)

    yield

    await engine.dispose()

app = FastAPI(lifespan=lifespan)

app.include_router(shortener.router)
app.include_router(redirect.router)
