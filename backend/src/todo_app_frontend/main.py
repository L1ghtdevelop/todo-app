from contextlib import asynccontextmanager
from datetime import UTC, datetime
from typing import Annotated
from uuid import uuid4

from fastapi import Depends, FastAPI, status
from fastapi.exceptions import HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, sessionmaker

DATABASE_URL = "postgresql+psycopg://postgres:admin@localhost:5432/postgres"
engine = create_engine(DATABASE_URL)
session_local = sessionmaker(engine)

class Base(DeclarativeBase):
    id: Mapped[str] = mapped_column(primary_key=True, default=lambda: str(uuid4()))

class TasksORM(Base):
    __tablename__ = "tasks"
    title: Mapped[str]
    completed: Mapped[bool] = mapped_column(default=False)

class CategoriesORM(Base):
    __tablename__ = "categories"
    name: Mapped[str]
    created_at: Mapped[str] = mapped_column(default=lambda: str(datetime.now(UTC)))


@asynccontextmanager
async def lifespan(_: FastAPI): #noqa: ANN201
    """Lifespan for database."""
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
)

class TaskScheme(BaseModel):
    id: str
    title: str
    completed: bool

class TaskCreateScheme(BaseModel):
    title: str

class TaskUpdateScheme(BaseModel):
    title: str | None = None
    completed: bool | None = None

class CategorieScheme(BaseModel):
    id: str
    name: str
    created_at: str

class CategorieCreateScheme(BaseModel):
    name: str

class CategorieUpdateScheme(BaseModel):
    name: str

tasks: list[TaskScheme] = []
categories: list[CategorieScheme] = []

def get_db(): #noqa: ANN201
    """Depends database for functions."""
    with session_local() as db:
        yield db

DBSession = Annotated[Session, Depends(get_db)]

def format_db_task_to_model(task_orm: TasksORM) -> TaskScheme:
    """Format TaskORM to TaskScheme."""
    return TaskScheme(
        id=task_orm.id,
        title=task_orm.title,
        completed=task_orm.completed,
    )

def format_db_cat_to_model(categorie_orm: CategoriesORM) -> CategorieScheme:
    """Format CategorieORM to CategorieScheme."""
    return CategorieScheme(
        id=categorie_orm.id,
        name=categorie_orm.name,
        created_at=categorie_orm.created_at,
    )

@app.get("/tasks")
def read_tasks(db: DBSession) -> list[TaskScheme]:
    """Get tasks from tasks."""
    tasks_from_db = db.scalars(select(TasksORM)).all()
    return [format_db_task_to_model(task) for task in tasks_from_db]

@app.post("/tasks", status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreateScheme, db: DBSession) -> TaskScheme:
    """Add task to tasks."""
    new_task: TasksORM = TasksORM(title=payload.title)
    db.add(new_task)
    db.commit()
    return format_db_task_to_model(new_task)

@app.patch("/tasks/{task_id}")
def update_task(task_id: str, payload: TaskUpdateScheme, db: DBSession) -> TaskScheme:
    """Update task from request."""
    task_for_update = db.get(TasksORM, task_id)

    if not task_for_update:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Item not found")

    if payload.title is not None:
        task_for_update.title = payload.title
    if payload.completed is not None:
        task_for_update.completed = payload.completed
    db.commit()
    return format_db_task_to_model(task_for_update)

@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: str, db: DBSession) -> None:
    """Delete task from request."""
    task_for_delete = db.get(TasksORM, task_id)
    db.delete(task_for_delete)
    db.commit()

@app.get("/categories")
def read_categories(db: DBSession) -> list[CategorieScheme]:
    """Get categories."""
    categories_db = db.scalars(select(CategoriesORM)).all()
    return [format_db_cat_to_model(task) for task in categories_db]

@app.post("/categories", status_code=status.HTTP_201_CREATED)
def create_categorie(payload: CategorieCreateScheme, db: DBSession) -> CategorieScheme:
    """Add a new categorie."""
    new_categorie: CategoriesORM = CategoriesORM(
        name=payload.name,
    )
    db.add(new_categorie)
    db.commit()
    return format_db_cat_to_model(new_categorie)

@app.patch("/categories/{categorie_id}")
def update_categorie(categorie_id: str,
                    payload: CategorieUpdateScheme,
                    db: DBSession,
    ) -> CategorieScheme:
    """Update categorie from payload."""
    categorie_to_update = db.get(CategoriesORM, categorie_id)
    if categorie_to_update is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    if payload.name is not None:
        categorie_to_update.name = payload.name
    db.commit()
    return format_db_cat_to_model(categorie_to_update)

@app.delete("/categories/{categorie_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_categorie(categorie_id: str, db: DBSession) -> None:
    """Delete category."""
    categorie_to_delete = db.get(CategoriesORM, categorie_id)
    db.delete(categorie_to_delete)
    db.commit()
