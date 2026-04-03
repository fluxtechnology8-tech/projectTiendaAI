import json
import os
import sqlite3
from pathlib import Path
from typing import Any, Dict, List, Optional

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from openai import OpenAI
from pydantic import BaseModel

app = FastAPI(title="Dashboard IA")

BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent
FRONTEND_DIR = PROJECT_DIR / "frontend"
ENV_FILE = BASE_DIR / ".env"


def load_env_file(env_path: Path) -> None:
    """Cargar variables desde un archivo .env simple sin dependencias extra."""
    if not env_path.exists():
        return

    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue

        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        os.environ.setdefault(key, value)


load_env_file(ENV_FILE)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Montar archivos estáticos
app.mount("/static", StaticFiles(directory=str(FRONTEND_DIR / "static")), name="static")

DATABASE_PATH = os.getenv("DATABASE_PATH", "../database/dashboard.db")
HOST = os.getenv("HOST", "0.0.0.0")
PORT = int(os.getenv("PORT", "8000"))
AI_API_KEY = os.getenv("OPENAI_API_KEY", "").strip()
AI_BASE_URL = os.getenv("OPENAI_BASE_URL", "").strip()
AI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini").strip()


def resolve_path(path_value: str) -> Path:
    path = Path(path_value)
    if path.is_absolute():
        return path
    return (BASE_DIR / path).resolve()


DB_PATH = resolve_path(DATABASE_PATH)
DB_PATH.parent.mkdir(parents=True, exist_ok=True)


def build_ai_client() -> Optional[OpenAI]:
    if not AI_API_KEY or AI_API_KEY == "tu-api-key-de-openai-aqui":
        return None

    client_kwargs: Dict[str, Any] = {"api_key": AI_API_KEY}
    if AI_BASE_URL:
        client_kwargs["base_url"] = AI_BASE_URL
    elif AI_API_KEY.startswith("gsk_"):
        client_kwargs["base_url"] = "https://api.groq.com/openai/v1"

    return OpenAI(**client_kwargs)


client = build_ai_client()


# Modelos Pydantic
class ChatMessage(BaseModel):
    message: str
    context: Optional[str] = None


class ProductCreate(BaseModel):
    nombre: str
    descripcion: str
    precio: float
    stock: int
    categoria: str


class VentaCreate(BaseModel):
    producto_id: int
    cantidad: int
    cliente: str


def init_db():
    """Inicializar base de datos con tablas de ejemplo"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Tabla Productos
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            precio REAL NOT NULL,
            stock INTEGER NOT NULL,
            categoria TEXT,
            fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Tabla Ventas
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ventas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            producto_id INTEGER,
            cantidad INTEGER NOT NULL,
            total REAL NOT NULL,
            cliente TEXT NOT NULL,
            fecha_venta TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (producto_id) REFERENCES productos (id)
        )
    """)

    # Tabla Inventario
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS inventario (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            producto_id INTEGER,
            ubicacion TEXT NOT NULL,
            cantidad INTEGER NOT NULL,
            fecha_actualizacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (producto_id) REFERENCES productos (id)
        )
    """)

    # Tabla Logistica
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS logistica (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            producto_id INTEGER,
            tipo TEXT NOT NULL,
            origen TEXT,
            destino TEXT,
            cantidad INTEGER NOT NULL,
            estado TEXT NOT NULL,
            fecha_envio TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (producto_id) REFERENCES productos (id)
        )
    """)

    # Insertar datos de ejemplo si no existen
    cursor.execute("SELECT COUNT(*) FROM productos")
    if cursor.fetchone()[0] == 0:
        productos_ejemplo = [
            ("Leche Entera 1L", "Leche fresca entera 1 litro", 1.50, 100, "Lácteos"),
            ("Pan Baget", "Pan francés baget", 0.80, 50, "Panadería"),
            ("Huevos Docena", "Huevos frescos docena", 2.50, 80, "Huevos"),
            ("Arroz 1kg", "Arroz blanco-grano largo 1kg", 1.20, 120, "Granos"),
            (
                "Fideos Spaghetti 500g",
                "Fideos spaghetti marca popular",
                0.90,
                60,
                "Pastas",
            ),
            ("Aceite Vegetal 1L", "Aceite de cocina vegetal 1L", 3.50, 40, "Aceites"),
            ("Azúcar 1kg", "Azúcar blanca refinada 1kg", 1.10, 90, "Endulzantes"),
            ("Café 250g", "Café molido tipo instantáneo", 4.50, 30, "Bebidas"),
            ("Gaseosa 2L", "Bebida gaseosa sabor cola 2L", 2.00, 75, "Bebidas"),
            ("Agua Mineral 500ml", "Agua mineral sin gas 500ml", 0.70, 200, "Bebidas"),
            (
                "Cerveza 6 Unidades",
                "Cerveza rubia 6 unidades lata",
                7.50,
                25,
                "Bebidas Alcohólicas",
            ),
            (
                "Vino Tinto 750ml",
                "Vino tinto reserva 750ml",
                8.00,
                15,
                "Bebidas Alcohólicas",
            ),
            (
                "Papel Higiénico 4 Rollos",
                "Papel higiénico doble hoja",
                2.80,
                100,
                "Higiene",
            ),
            ("Jabón de Baño", "Jabón de tocador antibacterial", 1.50, 80, "Higiene"),
            ("Shampoo 400ml", "Shampoo para cabello regular", 3.80, 45, "Higiene"),
            ("Pasta Dental", "Pasta dental/flúor 100g", 2.20, 60, "Higiene"),
            (
                "Cereal Matinal 500g",
                "Cereal flakes sabor miel 500g",
                4.00,
                35,
                "Cereales",
            ),
            (
                "Galletas Chocolate",
                "Galletas con chispas de chocolate",
                1.80,
                70,
                "Galletas",
            ),
            ("Papa Frita Bolsa", "Papas fritas saladas bolsa 150g", 2.00, 55, "Snacks"),
            ("Maní Salado 200g", "Maní tostado salado 200g", 2.50, 40, "Snacks"),
            (
                "Chocolate Tableta",
                "Chocolate con lechetableta 100g",
                1.90,
                65,
                "Confitería",
            ),
            ("Caramelos Menta", "Caramelos sabor menta caja", 1.20, 90, "Confitería"),
            ("Pollo Entero", "Pollo entero fresco kg", 5.50, 20, "Carnes"),
            ("Carne Molida 500g", "Carne molida de res 500g", 4.80, 25, "Carnes"),
            (
                "Hamburguesas 4 unidades",
                "Hamburguesas prefabricadas 4u",
                5.00,
                30,
                "Carnes",
            ),
            ("Salchichas 12 unidades", "Salchichas tipo viena 12u", 3.50, 35, "Carnes"),
            ("Pescado Filete 500g", "Filé de merluza 500g", 6.50, 15, "Pescados"),
            ("Papas 1kg", "Papas kuningas 1kg", 1.30, 80, "Verduras"),
            ("Cebollas 1kg", "Cebollas blanca 1kg", 0.90, 70, "Verduras"),
            ("Tomates 1kg", "Tomates frescos 1kg", 1.40, 60, "Verduras"),
            ("Zanahorias 1kg", "Zanahorias frescas 1kg", 1.00, 50, "Verduras"),
            ("Lechuga 1 unidad", "Lechuga criolla unidad", 1.20, 40, "Verduras"),
            ("Plátanos 1kg", "Plátanos maduros 1kg", 1.60, 65, "Frutas"),
            ("Manzanas 1kg", "Manzanas rojas 1kg", 3.00, 45, "Frutas"),
            ("Naranjas 1kg", "Naranjas valencia 1kg", 2.00, 55, "Frutas"),
            ("Uvas 500g", "Uvas verdes sin semillas 500g", 4.50, 20, "Frutas"),
            ("Limones 1kg", "Limones amarillos 1kg", 1.80, 40, "Frutas"),
            ("Yogur Fresco 500ml", "Yogur natural Entero 500ml", 2.80, 50, "Lácteos"),
            ("Queso Fresco 400g", "Queso fresco de venta 400g", 5.00, 25, "Lácteos"),
            ("Mantequilla 250g", "Mantequilla con sal 250g", 3.20, 35, "Lácteos"),
            ("Helado 1L", "Helado sabores variados 1L", 6.00, 20, "Congelados"),
            ("Pizza Congelada", "Pizza precocida grande", 5.50, 15, "Congelados"),
        ]
        cursor.executemany(
            "INSERT INTO productos (nombre, descripcion, precio, stock, categoria) VALUES (?, ?, ?, ?, ?)",
            productos_ejemplo,
        )

        # Ventas de ejemplo
        ventas_ejemplo = [
            (1, 2, 2599.98, "Empresa ABC"),
            (2, 5, 399.95, "Juan Pérez"),
            (3, 3, 449.97, "María García"),
        ]
        cursor.executemany(
            "INSERT INTO ventas (producto_id, cantidad, total, cliente) VALUES (?, ?, ?, ?)",
            ventas_ejemplo,
        )

        # Inventario de ejemplo
        inventario_ejemplo = [
            (1, "Almacén A", 10),
            (1, "Almacén B", 5),
            (2, "Almacén A", 50),
        ]
        cursor.executemany(
            "INSERT INTO inventario (producto_id, ubicacion, cantidad) VALUES (?, ?, ?)",
            inventario_ejemplo,
        )

    conn.commit()
    conn.close()


def get_db_schema():
    """Obtener esquema de la base de datos"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT sql FROM sqlite_master WHERE type='table'")
    schema = cursor.fetchall()

    conn.close()
    return "\n".join([s[0] for s in schema if s[0]])


def execute_query(query: str, params: tuple = ()) -> List[Dict]:
    """Ejecutar query y retornar resultados"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    try:
        cursor.execute(query, params)

        # Si es SELECT, retornar resultados
        if query.strip().upper().startswith("SELECT"):
            rows = cursor.fetchall()
            result = [dict(row) for row in rows]
        else:
            conn.commit()
            result = [
                {"affected_rows": cursor.rowcount, "message": "Operación exitosa"}
            ]

        conn.close()
        return result
    except Exception as e:
        conn.close()
        raise HTTPException(status_code=400, detail=f"Error en query: {str(e)}")


def chat_with_ai(user_message: str, context: str = None) -> Dict[str, Any]:
    """Procesar mensaje con OpenAI y ejecutar acciones en la BD"""
    if client is None:
        return {
            "action": "info",
            "sql": None,
            "response": (
                "Configura una API key valida en backend/.env para habilitar el chat IA. "
                "Puedes usar OPENAI_API_KEY con OpenAI o una clave compatible junto con OPENAI_BASE_URL."
            ),
            "data_format": "text",
        }

    schema = get_db_schema()

    system_prompt = f"""Eres un asistente experto en SQL y análisis de datos para un sistema de gestión empresarial.

ESQUEMA DE BASE DE DATOS:
{schema}

CAPACIDADES:
1. Generar consultas SQL para reportes y análisis
2. Crear, actualizar o eliminar registros
3. Generar insights y recomendaciones
4. Crear reportes en formato tabla o JSON

INSTRUCCIONES:
- Cuando el usuario pida información, genera una consulta SQL SELECT
- Cuando pida crear/actualizar/eliminar, genera INSERT/UPDATE/DELETE
- Siempre responde en JSON con esta estructura:
{{
  "action": "query|insert|update|delete|report|info",
  "sql": "la consulta SQL generada (o null si no aplica)",
  "response": "respuesta en lenguaje natural",
  "data_format": "table|json|text",
  "chart_type": "bar|line|pie|null" (si aplica visualización)
}}

EJEMPLOS:
- "Muestra los productos con stock bajo" -> SELECT con WHERE stock < 10
- "Crea un producto X" -> INSERT INTO productos
- "Reporte de ventas del mes" -> SELECT con agregaciones
- "Productos más vendidos" -> SELECT con JOIN y GROUP BY

Responde SOLO con JSON válido, sin markdown ni explicaciones adicionales."""

    try:
        response = client.chat.completions.create(
            model=AI_MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message},
            ],
            temperature=0.3,
        )

        ai_response = response.choices[0].message.content

        # Parsear respuesta JSON
        try:
            result = json.loads(ai_response)
        except:
            # Si no es JSON válido, intentar extraerlo
            start = ai_response.find("{")
            end = ai_response.rfind("}") + 1
            if start != -1 and end > start:
                result = json.loads(ai_response[start:end])
            else:
                result = {
                    "action": "info",
                    "sql": None,
                    "response": ai_response,
                    "data_format": "text",
                }

        # Ejecutar SQL si existe
        if result.get("sql"):
            try:
                data = execute_query(result["sql"])
                result["data"] = data
                result["rows_count"] = len(data)
            except Exception as e:
                result["error"] = str(e)
                result["data"] = []

        return result

    except Exception as e:
        return {
            "action": "error",
            "response": f"Error al procesar: {str(e)}",
            "data_format": "text",
        }


# Endpoints


@app.on_event("startup")
async def startup():
    init_db()


@app.get("/", response_class=HTMLResponse)
async def root():
    with open(FRONTEND_DIR / "templates" / "index.html", "r", encoding="utf-8") as f:
        return f.read()


@app.post("/api/chat")
async def chat(message: ChatMessage):
    """Endpoint principal del chat IA"""
    result = chat_with_ai(message.message, message.context)
    return result


@app.get("/api/productos")
async def get_productos():
    query = "SELECT * FROM productos ORDER BY id DESC"
    return execute_query(query)


@app.post("/api/productos")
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


@app.get("/api/ventas")
async def get_ventas():
    query = """
        SELECT v.*, p.nombre as producto_nombre
        FROM ventas v
        LEFT JOIN productos p ON v.producto_id = p.id
        ORDER BY v.fecha_venta DESC
    """
    return execute_query(query)


@app.post("/api/ventas")
async def create_venta(venta: VentaCreate):
    # Obtener precio del producto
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

    # Actualizar stock
    update_stock = "UPDATE productos SET stock = stock - ? WHERE id = ?"
    execute_query(update_stock, (venta.cantidad, venta.producto_id))

    return execute_query(query, params)


@app.get("/api/inventario")
async def get_inventario():
    query = """
        SELECT i.*, p.nombre as producto_nombre
        FROM inventario i
        LEFT JOIN productos p ON i.producto_id = p.id
        ORDER BY i.fecha_actualizacion DESC
    """
    return execute_query(query)


@app.get("/api/logistica")
async def get_logistica():
    query = """
        SELECT l.*, p.nombre as producto_nombre
        FROM logistica l
        LEFT JOIN productos p ON l.producto_id = p.id
        ORDER BY l.fecha_envio DESC
    """
    return execute_query(query)


@app.get("/api/stats")
async def get_stats():
    """Obtener estadísticas generales"""
    stats = {}

    # Total productos
    result = execute_query("SELECT COUNT(*) as total FROM productos")
    stats["total_productos"] = result[0]["total"]

    # Total ventas
    result = execute_query("SELECT COUNT(*) as total, SUM(total) as monto FROM ventas")
    stats["total_ventas"] = result[0]["total"]
    stats["monto_ventas"] = result[0]["monto"] or 0

    # Productos con stock bajo
    result = execute_query("SELECT COUNT(*) as total FROM productos WHERE stock < 10")
    stats["stock_bajo"] = result[0]["total"]

    # Valor total inventario
    result = execute_query("SELECT SUM(precio * stock) as valor FROM productos")
    stats["valor_inventario"] = result[0]["valor"] or 0

    return stats


@app.get("/api/reportes")
async def get_reportes(tipo: str = "general"):
    """Generar reportes según tipo"""
    reportes = {}

    if tipo in ["general", "ventas"]:
        # Reporte de ventas por producto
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
        # Reporte de inventario por categoría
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
        # Reporte de ventas por cliente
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
        # Resumen general
        result = execute_query("SELECT COUNT(*) as total FROM productos")
        reportes["total_productos"] = result[0]["total"]

        result = execute_query(
            "SELECT COUNT(*) as total, SUM(total) as monto FROM ventas"
        )
        reportes["total_ventas"] = result[0]["total"]
        reportes["monto_ventas"] = result[0]["monto"] or 0

        result = execute_query("SELECT SUM(precio * stock) as valor FROM productos")
        reportes["valor_inventario"] = result[0]["valor"] or 0

        result = execute_query(
            "SELECT COUNT(*) as total FROM productos WHERE stock < 10"
        )
        reportes["productos_stock_bajo"] = result[0]["total"]

    return reportes


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host=HOST, port=PORT)
