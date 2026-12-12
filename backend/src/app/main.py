from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routers.categorie import router_categories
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
app.include_router(router_categories)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
)
