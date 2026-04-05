from fastapi import APIRouter
from app.database import execute_query

router = APIRouter(prefix="/api/reportes", tags=["Reportes"])


@router.get("")
async def get_reportes(tipo: str = "general"):
    reportes = {}

    if tipo in ["general", "ventas"]:
        result = execute_query("""
            SELECT p.nombre as producto, 
                   SUM(v.cantidad) as cantidad_vendida,
                   SUM(v.total) as total_ventas
            FROM ventas v
            JOIN productos p ON v.producto_id = p.id
            GROUP BY p.id, p.nombre
            ORDER BY total_ventas DESC
        """)
        reportes["ventas_por_producto"] = result

    if tipo in ["general", "inventario"]:
        result = execute_query("""
            SELECT categoria, 
                   COUNT(*) as productos,
                   SUM(stock) as stock_total,
                   SUM(precio * stock) as valor_total
            FROM productos
            GROUP BY categoria
            ORDER BY valor_total DESC
        """)
        reportes["inventario_por_categoria"] = result

    if tipo in ["general", "clientes"]:
        result = execute_query("""
            SELECT cliente, 
                   COUNT(*) as num_compras,
                   SUM(total) as total_compras
            FROM ventas
            GROUP BY cliente
            ORDER BY total_compras DESC
            LIMIT 10
        """)
        reportes["ventas_por_cliente"] = result

    if tipo == "general":
        result = execute_query("SELECT COUNT(*) as total FROM productos")
        reportes["total_productos"] = result[0]["total"]

        result = execute_query("SELECT COUNT(*) as total, SUM(total) as monto FROM ventas")
        reportes["total_ventas"] = result[0]["total"]
        reportes["monto_ventas"] = result[0]["monto"] or 0

        result = execute_query("SELECT SUM(precio * stock) as valor FROM productos")
        reportes["valor_inventario"] = result[0]["valor"] or 0

        result = execute_query("SELECT COUNT(*) as total FROM productos WHERE stock < 10")
        reportes["productos_stock_bajo"] = result[0]["total"]

    return reportes