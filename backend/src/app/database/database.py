from sqlmodel import create_engine, Session
from .config import settings
from typing import Generator

# Create the database engine
engine = create_engine(
    settings.database_url,
    echo=settings.db_echo,  # Set to True to see SQL queries in logs
    pool_pre_ping=True,    # Verify connections before use
    pool_recycle=300,      # Recycle connections after 5 minutes
)

def get_session() -> Generator[Session, None, None]:
    """
    Get a database session.
    
    This function is meant to be used as a FastAPI dependency.
    """
    with Session(engine) as session:
        yield session