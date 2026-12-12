from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.services.categorie import CategorieService
from app.services.task import TaskServices

DBSession = Annotated[Session, Depends(get_db)]

def get_task_services(db: DBSession) -> TaskServices:
    """Return task services."""
    return TaskServices(db)

def get_categorie_services(db: DBSession) -> CategorieService:
    """Return categorie services."""
    return CategorieService(db)
