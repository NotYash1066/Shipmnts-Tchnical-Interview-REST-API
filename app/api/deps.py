"""FastAPI dependency injection.

Keeps dependencies like DB sessions, auth, and config in one place
so route handlers stay clean and testable.
"""
from sqlalchemy.orm import Session

from app.database import get_db as _get_db


# Re-export for convenient import across route modules
get_db = _get_db
