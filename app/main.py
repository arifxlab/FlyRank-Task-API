from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.health import router as health_router
from app.api.routes import router as task_router
from app.core.config import settings
from app.db.init_db import init_database


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_database()
    yield


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    debug=settings.debug,
    lifespan=lifespan,
)

app.include_router(task_router, prefix=settings.api_prefix)
app.include_router(health_router)


@app.get("/")
def root():
    return {
        "message": "FlyRank Task API is running!",
        "version": settings.app_version,
        "docs": "/docs",
    }
