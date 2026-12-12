from pydantic import BaseModel, ConfigDict


class CategorieScheme(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    name: str
    created_at: str

class CategorieCreateScheme(BaseModel):
    name: str

class CategorieUpdateScheme(BaseModel):
    name: str
