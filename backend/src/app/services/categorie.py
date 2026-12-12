from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.repositories.categorie import CategorieRepository
from app.schemes.categorie import CategorieCreateScheme, CategorieScheme, CategorieUpdateScheme


class CategorieService:
    def __init__(self, db: Session) -> None:
        """Init categorie service."""
        self.db = db
        self.categorie_repository = CategorieRepository(db)

    def get_all(self) -> list[CategorieScheme]:
        """Get all categories."""
        categories = self.categorie_repository.get_all()
        return [CategorieScheme.model_validate(categorie) for categorie in categories]

    def create(self, request: CategorieCreateScheme) -> CategorieScheme:
        """Create categorie."""
        new_categorie = self.categorie_repository.create(request.name)
        if new_categorie is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
        self.db.commit()
        return CategorieScheme.model_validate(new_categorie)

    def update(
        self,
        categorie_id: str,
        request: CategorieUpdateScheme) -> CategorieScheme:
        """Update categorie by id."""
        categorie_for_update = self.categorie_repository.get_by_id(categorie_id)
        if request.name is not None:
            categorie_for_update.name = request.name
        self.db.commit()
        return CategorieScheme.model_validate(categorie_for_update)

    def delete(self, categorie_id: str) -> None:
        """Delete categorie by id."""
        categorie_for_delete = self.categorie_repository.get_by_id(categorie_id)
        self.categorie_repository.delete(categorie_for_delete)
        self.db.commit()
