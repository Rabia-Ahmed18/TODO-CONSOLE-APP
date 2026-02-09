from sqlmodel import create_engine, Session
from ..core.config import settings
from typing import Generator

# Create the database engine with performance optimizations
engine = create_engine(
    settings.database_url,
    echo=settings.db_echo,  # Set to True to see SQL queries in logs
    pool_pre_ping=True,     # Verify connections before use
    pool_recycle=300,       # Recycle connections after 5 minutes
    pool_size=5,            # Reduced pool size to avoid potential issues
    max_overflow=10,        # Reduced overflow
    pool_timeout=10,        # Reduced timeout
    pool_reset_on_return='commit',  # Reset connection on return to pool
    connect_args={"check_same_thread": False}  # Allow multi-thread access for SQLite
)

def get_session() -> Generator[Session, None, None]:
    """
    Get a database session.

    This function is meant to be used as a FastAPI dependency.
    """
    with Session(engine) as session:
        yield session