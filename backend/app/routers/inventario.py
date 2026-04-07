from fastapi import APIRouter
from app.database import execute_query

router = APIRouter(prefix="/api/inventario", tags=["Inventario"])


@router.get("")
async def get_inventario():
    query = """
        SELECT i.*, p.nombre as producto_nombre
        FROM inventario i
        LEFT JOIN productos p ON i.producto_id = p.id
        ORDER BY i.fecha_actualizacion DESC
    """
    return execute_query(query)