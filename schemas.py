from pydantic import BaseModel
from typing import Optional

class Categoria(BaseModel):
    id: int
    nome: str
    class Config:
        orm_mode = True

class Centro(BaseModel):
    id: int
    nome: str
    class Config:
        orm_mode = True

class AtletaBase(BaseModel):
    nome: str
    cpf: str
    categoria_id: Optional[int] = None
    centro_id: Optional[int] = None

class AtletaCreate(AtletaBase):
    pass

class AtletaOut(BaseModel):
    id: int
    nome: str
    cpf: str
    categoria: Optional[Categoria] = None
    centro: Optional[Centro] = None

    class Config:
        orm_mode = True
