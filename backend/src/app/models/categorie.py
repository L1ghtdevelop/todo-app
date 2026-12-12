from datetime import UTC, datetime

from sqlalchemy.orm import Mapped, mapped_column

from .base import Base


class CategoriesORM(Base):
    __tablename__ = "categories"
    name: Mapped[str]
    created_at: Mapped[str] = mapped_column(default=lambda: str(datetime.now(UTC)))
