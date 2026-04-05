from fastapi import APIRouter
from app.database import execute_query

router = APIRouter(prefix="/api/logistica", tags=["Logistica"])


@router.get("")
async def get_logistica():
    query = """
        SELECT l.*, p.nombre as producto_nombre
        FROM logistica l
        LEFT JOIN productos p ON l.producto_id = p.id
        ORDER BY l.fecha_envio DESC
    """
    return execute_query(query)