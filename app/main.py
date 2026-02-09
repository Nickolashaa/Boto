import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import init_db
from app.endpoints import router

logger = logging.getLogger("shortener")


@asynccontextmanager
async def lifespan(app: FastAPI):
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )
    init_db()
    logger.info("Database initialized, app started")
    yield
    logger.info("App shutting down")


app = FastAPI(title="URL Shortener", lifespan=lifespan)
app.include_router(router)
