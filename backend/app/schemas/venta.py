from pydantic import BaseModel
from typing import Optional


class VentaCreate(BaseModel):
    producto_id: int
    cantidad: int
    cliente: str


class VentaResponse(BaseModel):
    id: int
    producto_id: int
    cantidad: int
    total: float
    cliente: str
    fecha_venta: Optional[str] = None
    producto_nombre: Optional[str] = None

    class Config:
        from_attributes = True