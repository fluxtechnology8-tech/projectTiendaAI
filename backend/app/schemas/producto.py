from pydantic import BaseModel
from typing import Optional


class ProductCreate(BaseModel):
    nombre: str
    descripcion: str
    precio: float
    stock: int
    categoria: str


class ProductResponse(BaseModel):
    id: int
    nombre: str
    descripcion: Optional[str] = None
    precio: float
    stock: int
    categoria: Optional[str] = None
    fecha_creacion: Optional[str] = None

    class Config:
        from_attributes = True