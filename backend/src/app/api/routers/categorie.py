from typing import Annotated

from fastapi import Depends, status
from fastapi.routing import APIRouter

from app.api.dependecies import get_categorie_services
from app.schemes.categorie import (
    CategorieCreateScheme,
    CategorieScheme,
    CategorieUpdateScheme,
)
from app.services.categorie import CategorieService

router_categories = APIRouter(prefix="/categories")

Categorie_Service = Annotated[CategorieService, Depends(get_categorie_services)]

@router_categories.get("")
def read_categories(categorie_service: Categorie_Service) -> list[CategorieScheme]:
    """Read all categories."""
    return categorie_service.get_all()

@router_categories.post("", status_code=status.HTTP_201_CREATED)
def create_categorie(
    categorie_service: Categorie_Service,
    request: CategorieCreateScheme,
) -> CategorieScheme:
    """Create categorie."""
    return categorie_service.create(request)

@router_categories.patch("/{categorie_id}")
def update_categorie(
    categorie_id: str,
    categorie_service: Categorie_Service,
    request: CategorieUpdateScheme,
) -> CategorieScheme:
    """Update categorie."""
    return categorie_service.update(categorie_id, request)

@router_categories.delete("/{categorie_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_categorie(
    categorie_id: str,
    categorie_service: Categorie_Service,
) -> None:
    """Delete categorie."""
    categorie_service.delete(categorie_id)
