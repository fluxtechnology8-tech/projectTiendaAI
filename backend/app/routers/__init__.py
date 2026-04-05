from app.routers.productos import router as productos_router
from app.routers.ventas import router as ventas_router
from app.routers.inventario import router as inventario_router
from app.routers.logistica import router as logistica_router
from app.routers.reportes import router as reportes_router
from app.routers.chat import router as chat_router

__all__ = [
    "productos_router",
    "ventas_router",
    "inventario_router",
    "logistica_router",
    "reportes_router",
    "chat_router",
]