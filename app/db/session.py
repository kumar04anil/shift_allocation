from collections.abc import Generator

from sqlalchemy.orm import Session

from app.db.database import SessionLocal
from app.db.database import engine
import app.models
from app.db.base import Base


def get_db() -> Generator[Session, None, None]:
    """
    FastAPI dependency that provides a database session.
    """
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()