from datetime import UTC, datetime
from uuid import uuid4

from fastapi import FastAPI, status
from fastapi.exceptions import HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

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

@app.get("/tasks")
def read_tasks() -> list[TaskScheme]:
    """Get tasks from tasks."""
    return tasks

@app.post("/tasks", status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreateScheme) -> TaskScheme:
    """Add task to tasks."""
    new_task: TaskScheme = TaskScheme(
        id=str(uuid4()),
        title=payload.title,
        completed=False,
    )
    tasks.append(new_task)
    return new_task

@app.patch("/tasks/{task_id}")
def update_task(task_id: str, payload: TaskUpdateScheme) -> TaskScheme:
    """Update task from request."""
    for task in tasks:
        if task.id == task_id:
            if payload.title:
                task.title = payload.title
            if payload.completed is not None:
                task.completed = payload.completed
            return task
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")

@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: str) -> None:
    """Delete task from request."""
    for task in tasks:
        if task.id == task_id:
            tasks.remove(task)

@app.get("/categories")
def read_categories() -> list[CategorieScheme]:
    """Get categories."""
    return categories

@app.post("/categories", status_code=status.HTTP_201_CREATED)
def create_categorie(payload: CategorieCreateScheme) -> CategorieScheme:
    """Add a new categorie."""
    new_categorie: CategorieScheme = CategorieScheme(
        id=str(uuid4()),
        name=payload.name,
        created_at=str(datetime.now(UTC)),
    )
    categories.append(new_categorie)
    return new_categorie

@app.patch("/categories/{categorie_id}")
def update_categorie(categorie_id: str,
    payload: CategorieUpdateScheme) -> CategorieScheme:
    """Update categorie from payload."""
    for categorie in categories:
        if categorie.id == categorie_id:
            categorie.name = payload.name
            return categorie
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")

@app.delete("/categories/{categorie_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_categorie(categorie_id: str) -> None:
    """Delete category."""
    for categorie in categories:
       if categorie.id == categorie_id:
          categories.remove(categorie)
