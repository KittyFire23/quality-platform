
from pydantic import BaseModel, Field


class UserCreate(BaseModel):
    nombre: str
    email: str
    rol: str
    password: str = Field(min_length=8, max_length=128)
