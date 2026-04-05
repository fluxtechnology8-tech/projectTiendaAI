from fastapi import APIRouter, HTTPException
from app.schemas.venta import VentaCreate
from app.database import execute_query

router = APIRouter(prefix="/api/ventas", tags=["Ventas"])


@router.get("")
async def get_ventas():
    query = """
        SELECT v.*, p.nombre as producto_nombre
        FROM ventas v
        LEFT JOIN productos p ON v.producto_id = p.id
        ORDER BY v.fecha_venta DESC
    """
    return execute_query(query)


@router.post("")
async def create_venta(venta: VentaCreate):
    producto = execute_query(
        "SELECT precio FROM productos WHERE id = ?", (venta.producto_id,)
    )
    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    total = producto[0]["precio"] * venta.cantidad

    query = """
        INSERT INTO ventas (producto_id, cantidad, total, cliente)
        VALUES (?, ?, ?, ?)
    """
    params = (venta.producto_id, venta.cantidad, total, venta.cliente)

    update_stock = "UPDATE productos SET stock = stock - ? WHERE id = ?"
    execute_query(update_stock, (venta.cantidad, venta.producto_id))

    return execute_query(query, params)