from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.routing import asynccontextmanager

from app.api.routers.task import router_task
from app.database.session import engine
from app.models.base import Base


@asynccontextmanager
async def lifespan(_: FastAPI): #noqa: ANN201
    """Lifespan for database."""
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(lifespan=lifespan)
app.include_router(router_task)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
)

# @app.get("/categories")
# def read_categories(db: DBSession) -> list[CategorieScheme]:
#     """Get categories."""
#     categories_db = db.scalars(select(CategoriesORM)).all()
#     return [format_db_cat_to_model(task) for task in categories_db]
#
# @app.post("/categories", status_code=status.HTTP_201_CREATED)
# def create_categorie(payload: CategorieCreateScheme, db: DBSession) -> CategorieScheme:
#     """Add a new categorie."""
#     new_categorie: CategoriesORM = CategoriesORM(
#         name=payload.name,
#     )
#     db.add(new_categorie)
#     db.commit()
#     return format_db_cat_to_model(new_categorie)
#
# @app.patch("/categories/{categorie_id}")
# def update_categorie(categorie_id: str,
#                     payload: CategorieUpdateScheme,
#                     db: DBSession,
#     ) -> CategorieScheme:
#     """Update categorie from payload."""
#     categorie_to_update = db.get(CategoriesORM, categorie_id)
#     if categorie_to_update is None:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
#     if payload.name is not None:
#         categorie_to_update.name = payload.name
#     db.commit()
#     return format_db_cat_to_model(categorie_to_update)
#
# @app.delete("/categories/{categorie_id}", status_code=status.HTTP_204_NO_CONTENT)
# def delete_categorie(categorie_id: str, db: DBSession) -> None:
#     """Delete category."""
#     categorie_to_delete = db.get(CategoriesORM, categorie_id)
#     db.delete(categorie_to_delete)
#     db.commit()
