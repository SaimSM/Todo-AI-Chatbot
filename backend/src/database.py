from sqlmodel import create_engine
from sqlmodel import Session
from sqlmodel import SQLModel

from backend.src.config.settings import get_settings

settings = get_settings()

engine = create_engine(settings.DATABASE_URL)


def create_db_and_tables():
    """Creates database tables based on SQLModel metadata."""
    SQLModel.metadata.create_all(engine)


def get_session():
    """Dependency to provide a database session."""
    with Session(engine) as session:
        yield session
