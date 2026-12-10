"""FastAPI entry point for Atlas Enterprise AI."""
import logging

import psycopg
from fastapi import FastAPI, status
from fastapi.responses import JSONResponse

from app.config import settings
from app.db import check_database_connection

logging.basicConfig(
    level=settings.log_level.upper(),
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)

app = FastAPI(
    title=settings.app_name,
    description="An enterprise knowledge assistant powered by retrieval-augmented generation.",
    version="0.1.0",
)


@app.get("/", tags=["General"])
def root() -> dict[str, str]:
    """Basic service information."""
    return {"name": settings.app_name, "status": "running"}


@app.get("/health", tags=["Health"])
def health() -> dict[str, str]:
    """Liveness check; does not require external services."""
    return {"status": "ok"}


@app.get("/health/db", tags=["Health"])
def database_health():
    """Readiness check for the PostgreSQL dependency."""
    try:
        check_database_connection()
        return {"status": "ok", "database": "connected"}
    except psycopg.Error:
        logger.exception("PostgreSQL health check failed")
        return JSONResponse(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            content={"status": "error", "database": "unavailable"},
        )
