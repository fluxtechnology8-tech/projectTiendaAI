# 🏗️ Arquitectura del Sistema - Dashboard IA

## Diagrama de Componentes

```
┌─────────────────────────────────────────────────────────────────┐
│                        FRONTEND (Browser)                        │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────────┐  │
│  │  Dashboard   │  │   Módulos    │  │     Chat IA          │  │
│  │  Principal   │  │  CRUD        │  │   (Conversacional)   │  │
│  └──────────────┘  └──────────────┘  └──────────────────────┘  │
│         │                  │                     │               │
│         └──────────────────┴─────────────────────┘               │
│                            │                                     │
│                     HTML + Tailwind CSS                          │
│                     JavaScript + SweetAlert2                     │
└─────────────────────────────┬───────────────────────────────────┘
                              │ HTTP/REST
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      BACKEND (FastAPI)                           │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────────┐  │
│  │   API REST   │  │   Chat IA    │  │   Database           │  │
│  │  Endpoints   │  │   Engine     │  │   Manager            │  │
│  └──────────────┘  └──────────────┘  └──────────────────────┘  │
│         │                  │                     │               │
│         │                  ▼                     │               │
│         │         ┌────────────────┐             │               │
│         │         │  OpenAI API    │             │               │
│         │         │  GPT-4o-mini   │             │               │
│         │         └────────────────┘             │               │
│         │                  │                     │               │
│         └──────────────────┴─────────────────────┘               │
│                            │                                     │
└─────────────────────────────┬───────────────────────────────────┘
                              │ SQL Queries
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      BASE DE DATOS (SQLite)                      │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────────┐  │
│  │  productos   │  │    ventas    │  │    inventario        │  │
│  └──────────────┘  └──────────────┘  └──────────────────────┘  │
│  ┌──────────────┐                                               │
│  │  logistica   │                                               │
│  └──────────────┘                                               │
└─────────────────────────────────────────────────────────────────┘
```

## Flujo de Datos - Chat IA

```
┌─────────────┐
│   Usuario   │
└──────┬──────┘
       │ 1. Escribe consulta en lenguaje natural
       │    "Muestra productos con stock bajo"
       ▼
┌─────────────────────┐
│   Frontend (JS)     │
└──────┬──────────────┘
       │ 2. POST /api/chat
       │    { message: "..." }
       ▼
┌─────────────────────────────────────────┐
│   Backend - Endpoint /api/chat          │
│   ┌─────────────────────────────────┐   │
│   │  1. Recibe mensaje              │   │
│   │  2. Obtiene esquema de BD       │   │
│   │  3. Prepara prompt del sistema  │   │
│   └─────────────┬───────────────────┘   │
└─────────────────┼───────────────────────┘
                  │ 3. Envía a OpenAI
                  ▼
┌────────────────────────────────────────┐
│   OpenAI API (GPT-4o-mini)             │
│   ┌────────────────────────────────┐   │
│   │  Analiza consulta              │   │
│   │  Genera SQL apropiado          │   │
│   │  Determina tipo de operación   │   │
│   │  Formatea respuesta            │   │
│   └────────────┬───────────────────┘   │
└────────────────┼───────────────────────┘
                 │ 4. Retorna JSON con SQL
                 │    {
                 │      action: "query",
                 │      sql: "SELECT ...",
                 │      response: "...",
                 │      data_format: "table"
                 │    }
                 ▼
┌─────────────────────────────────────────┐
│   Backend - Procesador de Respuesta     │
│   ┌─────────────────────────────────┐   │
│   │  1. Parsea respuesta JSON       │   │
│   │  2. Ejecuta SQL generado        │   │
│   │  3. Obtiene resultados de BD    │   │
│   │  4. Agrega datos a respuesta    │   │
│   └─────────────┬───────────────────┘   │
└─────────────────┼───────────────────────┘
                  │ 5. Ejecuta query
                  ▼
┌────────────────────────────────────────┐
│   Base de Datos (SQLite)                │
│   ┌────────────────────────────────┐   │
│   │  Ejecuta: SELECT * FROM        │   │
│   │  productos WHERE stock < 10    │   │
│   └────────────┬───────────────────┘   │
└────────────────┼───────────────────────┘
                 │ 6. Retorna filas
                 ▼
┌─────────────────────────────────────────┐
│   Backend - Formatea Respuesta          │
│   {                                      │
│     action: "query",                     │
│     sql: "SELECT ...",                   │
│     response: "Aquí están los productos  │
│                con stock bajo",          │
│     data: [ {...}, {...} ],              │
│     rows_count: 3                        │
│   }                                      │
└─────────────────┬───────────────────────┘
                  │ 7. Envía JSON al frontend
                  ▼
┌─────────────────────────────────────────┐
│   Frontend - Renderiza Respuesta        │
│   ┌────────────────────────────────┐   │
│   │  1. Muestra texto de respuesta │   │
│   │  2. Renderiza tabla con datos  │   │
│   │  3. Muestra contador de filas  │   │
│   └────────────────────────────────┘   │
└─────────────────────────────────────────┘
```

## Componentes Principales

### 1. Frontend (Client-Side)

**Tecnologías:**
- HTML5
- Tailwind CSS 3.x
- JavaScript (Vanilla)
- Font Awesome 6.x
- Google Fonts (Inter)
- SweetAlert2

**Responsabilidades:**
- Renderizar interfaz de usuario
- Manejar interacciones del usuario
- Realizar llamadas HTTP a la API
- Mostrar datos en tablas y gráficos
- Gestionar estado de la aplicación (básico)

**Archivos Clave:**
- `frontend/templates/index.html` - Template principal
- `frontend/static/js/app.js` - Lógica de la aplicación
- `frontend/static/css/custom.css` - Estilos personalizados

### 2. Backend (Server-Side)

**Tecnologías:**
- Python 3.8+
- FastAPI 0.104+
- Uvicorn (ASGI server)
- OpenAI API Client 1.3+
- SQLite3

**Responsabilidades:**
- Servir API RESTful
- Procesar solicitudes del chat IA
- Generar SQL dinámicamente
- Ejecutar queries en la base de datos
- Gestionar lógica de negocio
- Validar datos de entrada

**Archivos Clave:**
- `backend/main.py` - Aplicación principal
- `backend/requirements.txt` - Dependencias Python

### 3. Sistema de IA (OpenAI Integration)

**Modelo:** GPT-4o-mini (económico y rápido)

**Responsabilidades:**
- Interpretar consultas en lenguaje natural
- Generar SQL válido y seguro
- Determinar tipo de operación (SELECT, INSERT, UPDATE, DELETE)
- Formatear respuestas contextuales
- Proporcionar insights y recomendaciones

**Prompt Engineering:**
- System prompt con esquema de BD completo
- Ejemplos de queries comunes
- Instrucciones de formato JSON
- Restricciones de seguridad

### 4. Base de Datos

**Motor:** SQLite3

**Esquema:**
- `productos` - Catálogo de productos
- `ventas` - Registro de transacciones
- `inventario` - Control de stock por ubicación
- `logistica` - Gestión de envíos y movimientos

**Características:**
- Datos de ejemplo precargados
- Timestamps automáticos
- Foreign keys habilitadas
- Índices en campos comunes

## Patrones de Diseño Implementados

### 1. MVC Modificado
- **Model:** Base de datos SQLite + funciones de acceso
- **View:** Templates HTML + JavaScript
- **Controller:** Endpoints FastAPI

### 2. Repository Pattern
- Funciones `execute_query()` abstraen acceso a BD
- Centraliza manejo de errores de BD
- Facilita cambio de motor de BD

### 3. Service Layer
- `chat_with_ai()` encapsula lógica de IA
- `init_db()` maneja inicialización
- `get_db_schema()` proporciona metadata

### 4. API First
- Todo pasa por endpoints REST
- Frontend completamente desacoplado
- Facilita integración con otros clientes

## Flujo de una Operación CRUD (Crear Producto)

```
Usuario → Clic "Nuevo Producto" → Modal SweetAlert2 → Llena formulario
    ↓
Frontend valida datos → POST /api/productos con JSON
    ↓
Backend recibe request → Valida con Pydantic
    ↓
Ejecuta INSERT INTO productos (...)
    ↓
SQLite guarda registro → Retorna ID
    ↓
Backend retorna success → Frontend muestra SweetAlert success
    ↓
Frontend recarga lista → GET /api/productos → Actualiza tabla
```

## Seguridad

### Medidas Implementadas:
1. **Validación de Entrada:** Pydantic models
2. **Parametrización SQL:** Uso de placeholders (?)
3. **CORS Configurado:** Permite solo orígenes específicos
4. **Rate Limiting:** Recomendado para producción
5. **Secrets Management:** Variables de entorno (.env)

### Medidas Recomendadas para Producción:
1. Autenticación JWT
2. HTTPS obligatorio
3. Rate limiting por IP
4. Input sanitization adicional
5. Logging de auditoría
6. Backups automáticos

## Escalabilidad

### Actualmente:
- SQLite (monousuario)
- Un proceso Uvicorn
- Sin caché
- Sin queue de tareas

### Para Escalar:
1. **Base de Datos:** Migrar a PostgreSQL/MySQL
2. **Servidor:** Múltiples workers con Gunicorn
3. **Caché:** Redis para queries frecuentes
4. **Queue:** Celery para tareas pesadas
5. **Load Balancer:** Nginx para múltiples instancias
6. **CDN:** Para archivos estáticos

## Performance

### Optimizaciones Actuales:
- Queries limitadas por defecto
- Índices en tablas principales
- Respuestas JSON compactas
- Assets minificados (CDN)

### Métricas Estimadas:
- Tiempo respuesta API: 100-300ms
- Tiempo respuesta Chat IA: 1-3s (depende de OpenAI)
- Capacidad concurrente: ~100 usuarios con configuración básica

## Monitoreo Recomendado

1. **Application Logs:**
   - Requests HTTP
   - Errores de BD
   - Llamadas a OpenAI
   - Tiempos de respuesta

2. **Business Metrics:**
   - Consultas más frecuentes al chat
   - Operaciones CRUD por módulo
   - Tasa de error de queries generadas
   - Uso de API de OpenAI (tokens)

3. **System Metrics:**
   - CPU/RAM usage
   - Tamaño de BD
   - Latencia de red
   - Uptime

## Extensibilidad

### Fácil de Agregar:
- ✅ Nuevas tablas (automático en chat IA)
- ✅ Nuevos endpoints REST
- ✅ Nuevos módulos frontend
- ✅ Widgets personalizados
- ✅ Reportes adicionales

### Requiere Refactoring:
- Autenticación multiusuario
- Permisos granulares
- Múltiples idiomas (i18n)
- Theming dinámico
- GraphQL en lugar de REST

---

**Versión:** 1.0.0
**Última Actualización:** Marzo 2026
