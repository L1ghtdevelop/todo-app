from collections.abc import Sequence

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.categorie import CategorieORM


class CategorieRepository:
    def __init__(self, db: Session) -> None:
        """Init categorie repository."""
        self.db = db

    def get_all(self) -> Sequence[CategorieORM]:
        """Get all categories."""
        return self.db.scalars(select(CategorieORM)).all()

    def get_by_id(self, categorie_id: str) -> CategorieORM:
        """Get one categorie by id."""
        categorie = self.db.get(CategorieORM, categorie_id)
        if categorie is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Categorie not found",
            )
        return categorie

    def create(self, title: str) -> CategorieORM:
        """Create a new categorie."""
        new_categorie: CategorieORM = CategorieORM(name=title)
        self.db.add(new_categorie)
        return new_categorie

    def delete(self, categorie: CategorieORM) -> None:
        """Delete categorie by id."""
        self.db.delete(categorie)
