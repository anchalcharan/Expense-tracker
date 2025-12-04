"""
Database setup utilities.

This module configures a local SQLite database using SQLAlchemy and exposes
helpers to create tables and obtain sessions.
"""

from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, declarative_base, sessionmaker

DB_PATH = Path("expense_tracker.sqlite3")

# echo=True is noisy; keep it False for a cleaner console during evaluation.
engine = create_engine(f"sqlite:///{DB_PATH}", echo=False, future=True)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)

Base = declarative_base()


def init_db() -> None:
    """Create tables if they do not already exist."""
    from models import Budget, Category, Expense  # noqa: F401 - imported for side effects

    Base.metadata.create_all(bind=engine)


def get_session() -> Session:
    """Return a new SQLAlchemy session."""
    return SessionLocal()


