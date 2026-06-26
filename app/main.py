"""FastAPI application entry point for the TaskFlow API."""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.core.config import settings
from app.core.database import create_tables
from app.routers.health import router as health_router
from app.routers.tasks import router as tasks_router

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup / shutdown lifecycle for the TaskFlow API."""
    # Startup: create database tables (SQLite / dev only)
    create_tables()
    logger.info("Database tables created")
    yield
    # Shutdown: nothing to clean up for sync SQLite
    logger.info("Application shutdown complete")


app = FastAPI(
    title="TaskFlow API",
    version="1.0.0",
    description="Task management REST API",
    lifespan=lifespan,
)

# ---------------------------------------------------------------------------
# CORS middleware — permissive for a single-tier server app, no credentials
# ---------------------------------------------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------------------------------------------------------
# Include routers
# ---------------------------------------------------------------------------
app.include_router(health_router)  # no prefix — serves / and /health
app.include_router(tasks_router, prefix="/api/tasks")  # prefix set HERE only


# ---------------------------------------------------------------------------
# Custom exception handlers — guarantee JSON-only error responses
# ---------------------------------------------------------------------------
@app.exception_handler(404)
async def not_found_handler(request: Request, exc: Exception) -> JSONResponse:
    """Return a JSON body for every 404, whether raised by app code or the framework."""
    return JSONResponse(status_code=404, content={"detail": "Not Found"})


@app.exception_handler(405)
async def method_not_allowed_handler(request: Request, exc: Exception) -> JSONResponse:
    """Return a JSON body for 405 Method Not Allowed."""
    return JSONResponse(status_code=405, content={"detail": "Method Not Allowed"})


@app.exception_handler(500)
async def internal_error_handler(request: Request, exc: Exception) -> JSONResponse:
    """Log the traceback and return a safe JSON 500 — never leak internals."""
    logger.exception("Internal server error")
    return JSONResponse(status_code=500, content={"detail": "Internal Server Error"})


# ---------------------------------------------------------------------------
# Direct-run entry point (uvicorn)
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", host="0.0.0.0", port=settings.PORT, reload=False)
