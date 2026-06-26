"""Health-check router — dependency-free liveness endpoints."""

from fastapi import APIRouter

router = APIRouter(tags=["Health"])


@router.get("/")
async def root() -> dict[str, str]:
    """Root liveness probe — returns 200 with no DB or secret access."""
    return {"status": "ok"}


@router.get("/health")
async def health() -> dict[str, str]:
    """Conventional liveness / monitoring endpoint."""
    return {"status": "ok"}
