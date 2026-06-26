"""Database engine and session setup for the TaskFlow API."""

import logging
from collections.abc import Generator
from pathlib import Path

from sqlalchemy.engine import make_url
from sqlmodel import Session, SQLModel, create_engine

from app.core.config import settings

logger = logging.getLogger(__name__)

_url = make_url(settings.DATABASE_URL)

# For file-based SQLite, ensure the parent directory exists.
# SQLite creates the DB file but never its parent directory.
if (
    _url.drivername.startswith("sqlite")
    and _url.database
    and _url.database != ":memory:"
):
    Path(_url.database).parent.mkdir(parents=True, exist_ok=True)

# Build connect_args for SQLite (check_same_thread required for sync driver).
_connect_args: dict[str, bool] = {}
if _url.drivername.startswith("sqlite"):
    _connect_args["check_same_thread"] = False

engine = create_engine(
    settings.DATABASE_URL,
    connect_args=_connect_args,
    echo=False,
)


def get_session() -> Generator[Session, None, None]:
    """FastAPI dependency that yields a SQLModel session and closes it after use."""
    with Session(engine) as session:
        yield session


def create_tables() -> None:
    """Create all tables defined by SQLModel metadata.

    Intended for SQLite / dev use only — call from the lifespan, not at import time.
    """
    SQLModel.metadata.create_all(engine)
