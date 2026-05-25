from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.v1.router import api_router
from app.core.logging import logger, setup_logging
from app.services.health_service import check_database_connection


@asynccontextmanager
async def lifespan(_: FastAPI):
    setup_logging()
    ok, detail = check_database_connection()
    if ok:
        logger.info("Database connection established")
    else:
        logger.warning("Database connection failed at startup: %s", detail)
    yield
    logger.info("Shutting down AIOS backend")


app = FastAPI(title="AIOS API", version="0.2.0", lifespan=lifespan)
app.include_router(api_router)


@app.get("/health")
def health_check() -> dict:
    ok, detail = check_database_connection()
    return {
        "status": "ok" if ok else "degraded",
        "service": "AIOS-backend",
        "database": {"connected": ok, "detail": detail},
    }
