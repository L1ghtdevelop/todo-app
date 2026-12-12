from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.config import get_settings

settings = get_settings()

engine = create_engine(settings.DATABASE_URL)
session_local = sessionmaker(engine)

def get_db(): #noqa: ANN201
    """Depends database for functions."""
    with session_local() as db:
        yield db
