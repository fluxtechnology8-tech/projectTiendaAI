from fastapi import APIRouter, HTTPException
from app.schemas.producto import ProductCreate
from app.database import execute_query

router = APIRouter(prefix="/api/productos", tags=["Productos"])


@router.get("")
async def get_productos():
    query = "SELECT * FROM productos ORDER BY id DESC"
    return execute_query(query)


@router.post("")
async def create_producto(producto: ProductCreate):
    query = """
        INSERT INTO productos (nombre, descripcion, precio, stock, categoria)
        VALUES (?, ?, ?, ?, ?)
    """
    params = (
        producto.nombre,
        producto.descripcion,
        producto.precio,
        producto.stock,
        producto.categoria,
    )
    return execute_query(query, params)