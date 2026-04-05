# Modularización del Backend

## Estructura del Proyecto

```
backend/
├── app/                    # Código principal modularizado
│   ├── main.py            # Entry point de la aplicación
│   ├── config.py          # Configuración y variables de entorno
│   ├── database.py        # Conexión y operaciones con la BD
│   ├── models/            # Modelos SQLAlchemy (futuro uso)
│   ├── schemas/           # Modelos Pydantic (validación de datos)
│   ├── routers/           # Endpoints de la API
│   └── services/          # Lógica de negocio (ej: Chat IA)
├── seed.py                # Datos de ejemplo (legacy)
├── test_api.py            # Pruebas de la API
├── requirements.txt       # Dependencias del proyecto
└── .env                   # Variables de entorno
```

---

## Comunicación entre Carpetas

```
┌─────────────┐     ┌──────────────┐     ┌─────────────┐
│   routers   │────▶│   schemas    │◀────│    main     │
│  (endpoint) │     │ (validación) │     │ (entry point)
└─────────────┘     └──────────────┘     └─────────────┘
       │                    │                   │
       ▼                    ▼                   ▼
┌─────────────────────────────────────────────────────┐
│                    database.py                      │
│              (ejecuta queries + init)               │
└─────────────────────────────────────────────────────┘
       │
       ▼
┌─────────────┐     ┌──────────────┐
│  services   │────▶│    config    │
│  (lógica IA) │     │ (settings)  │
└─────────────┘     └──────────────┘
```

### Imports entre módulos:

| Desde       | Importar de     | Para                 |
|-------------|----------------|-----------------------|
| `routers/`  | `app.schemas`  | Validar request       |
| `routers/`  | `app.database` | Ejecutar queries      |
| `services/` | `app.config`   | Obtener API keys      |
| `services/` | `app.database` | Query a BD            |
| `main`      | `app.routers`  | Registrar endpoints   |
| `main`      | `app.config`   | Settings del servidor |

---

## Flujo Completo: Petición → Respuesta

```
Usuario → FastAPI → Router → Schema → Database → SQLite → Response
                ↓              ↓
            Services ← Config (AI)
```

### Paso a paso:

1. **Usuario** envía request (ej: `POST /api/productos` con JSON)

2. **FastAPI** (`app/main.py`) recibe y enruta al router correspondiente

3. **Router** (`app/routers/productos.py`)
   - Recibe el body
   - Lo valida usando el Schema de Pydantic
   - Llama a `execute_query()` para ejecutar SQL

4. **Schema** (`app/schemas/producto.py`)
   - Pydantic valida tipos y campos requeridos
   - Si es inválido → FastAPI retorna error 422 automáticamente

5. **Database** (`app/database.py`)
   - Ejecuta SQL con sqlite3
   - Si es SELECT → retorna datos
   - Si es INSERT/UPDATE/DELETE → commit y retorna éxito

6. **Respuesta** → Database → Router → Usuario
   - JSON con datos o mensaje de éxito

---

### Flujo especial: Chat IA

1. **Usuario** → `POST /api/chat` con `{ "message": "..." }`

2. **Router** (`app/routers/chat.py`) → llama a `chat_with_ai()`

3. **Service** (`app/services/ai_service.py`)
   - Obtiene schema de la BD (`database.get_db_schema()`)
   - Prepara prompt con el schema
   - Envía a OpenAI/Groq usando el cliente de `config`
   - Recibe respuesta con SQL generado
   - Ejecuta el SQL (`database.execute_query()`)
   - Retorna respuesta textual + datos

4. **Respuesta** → Service → Router → Usuario
   - JSON con: response, sql, data, rows_count

---

## Preguntas Frecuentes

### ¿Dónde están los endpoints?

Los endpoints están en `app/routers/`. Cada archivo corresponde a un módulo:

| Archivo         | Prefijo           | Descripción             |
|-----------------|-------------------|-------------------------|
| `productos.py`  | `/api/productos`  | CRUD de productos       |
| `ventas.py`     | `/api/ventas`     | Registro de ventas      |
| `inventario.py` | `/api/inventario` | Control de inventario   |
| `logistica.py`  | `/api/logistica`  | Gestión logística       |
| `reportes.py`   | `/api/reportes`   | Reportes y estadísticas |
| `chat.py`       | `/api/chat`       | Chat con IA             |

### ¿Cómo agregar un nuevo endpoint?

1. Crear o usar un archivo existente en `app/routers/`
2. Definir el router con `APIRouter(prefix=..., tags=...)`
3. Crear las funciones con `@router.get()` o `@router.post()`
4. Registrar en `app/main.py` con `app.include_router(router)`

Ejemplo en `app/routers/productos.py`:
```python
from fastapi import APIRouter
from app.schemas.producto import ProductCreate
from app.database import execute_query

router = APIRouter(prefix="/api/productos", tags=["Productos"])

@router.get("")
async def get_productos():
    return execute_query("SELECT * FROM productos")

@router.post("")
async def create_producto(producto: ProductCreate):
    query = "INSERT INTO productos ..."
    return execute_query(query, params)
```

### ¿Dónde está la lógica del Chat IA?

En `app/services/ai_service.py` → función `chat_with_ai()`

Aquí se encuentra:
- Obtención del schema de la BD
- Construcción del prompt para OpenAI/Groq
- Parseo de la respuesta JSON
- Ejecución del SQL generado

### ¿Cómo agregar nuevas variables de entorno?

En `app/config.py` → clase `Settings(BaseSettings)`

```python
class Settings(BaseSettings):
    # Variables existentes
    DATABASE_PATH: str = "../database/dashboard.db"
    OPENAI_API_KEY: str = ""
    
    # Nueva variable
    MI_NUEVA_VARIABLE: str = "valor_por_defecto"
```

Luego usar en cualquier lugar:
```python
from app.config import settings
print(settings.MI_NUEVA_VARIABLE)
```

### ¿Cómo ejecutar el servidor?

```bash
cd backend
source venv/bin/activate
python -m app.main
```

El servidor corre en `http://0.0.0.0:8000`

### ¿Qué pasó con el old `main.py`?

El archivo `backend/main.py` (al nivel de `app/`) es **obsoleto**. Ya no se usa.
Todo el código está ahora en `backend/app/main.py`.

### ¿Qué hay en `app/models/`?

Los modelos SQLAlchemy están definidos pero **no se usan activamente**.
Actualmente se hace query directo a SQLite. Los models están listos
para cuando se migre a MySQL y se quiera usar ORM.

### ¿Cómo agregar un nuevo Schema?

1. Crear archivo en `app/schemas/` (ej: `inventario.py`)
2. Definir clases con `BaseModel` de Pydantic
3. Exportar en `app/schemas/__init__.py`

---

## Referencias

- **FastAPI**: https://fastapi.tiangolo.com/
- **Pydantic**: https://docs.pydantic.dev/
- **SQLAlchemy**: https://docs.sqlalchemy.org/