from pathlib import Path
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

from app.config import settings, FRONTEND_DIR
from app.database import init_db
from app.routers import (
    productos_router,
    ventas_router,
    inventario_router,
    logistica_router,
    reportes_router,
    chat_router,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(title="Dashboard IA", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory=str(FRONTEND_DIR / "static")), name="static")

app.include_router(productos_router)
app.include_router(ventas_router)
app.include_router(inventario_router)
app.include_router(logistica_router)
app.include_router(reportes_router)
app.include_router(chat_router)


@app.get("/", response_class=HTMLResponse)
async def root():
    with open(FRONTEND_DIR / "templates" / "index.html", "r", encoding="utf-8") as f:
        return f.read()


@app.get("/api/stats")
async def get_stats():
    from app.database import execute_query

    stats = {}

    result = execute_query("SELECT COUNT(*) as total FROM productos")
    stats["total_productos"] = result[0]["total"]

    result = execute_query("SELECT COUNT(*) as total, SUM(total) as monto FROM ventas")
    stats["total_ventas"] = result[0]["total"]
    stats["monto_ventas"] = result[0]["monto"] or 0

    result = execute_query("SELECT COUNT(*) as total FROM productos WHERE stock < 10")
    stats["stock_bajo"] = result[0]["total"]

    result = execute_query("SELECT SUM(precio * stock) as valor FROM productos")
    stats["valor_inventario"] = result[0]["valor"] or 0

    return stats


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=settings.HOST, port=settings.PORT)