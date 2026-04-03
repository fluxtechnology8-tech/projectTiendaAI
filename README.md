# Dashboard IA - Gestión Empresarial Inteligente

Dashboard completo con inteligencia artificial para gestión de productos, ventas, inventario y logística. Incluye chat IA que permite realizar consultas en lenguaje natural, generar reportes y ejecutar operaciones CRUD dinámicamente.

## 🚀 Características

### Backend (FastAPI)
- ✅ API RESTful completa
- ✅ Integración con OpenAI GPT-4
- ✅ Base de datos SQLite
- ✅ Endpoints para Productos, Ventas, Inventario y Logística
- ✅ Chat IA que genera SQL dinámicamente
- ✅ Procedimientos almacenados dinámicos mediante IA

### Frontend
- ✅ Interfaz moderna con Tailwind CSS
- ✅ Dashboard con estadísticas en tiempo real
- ✅ Tablas interactivas para cada módulo
- ✅ Chat IA integrado con UI conversacional
- ✅ SweetAlert2 para modales elegantes
- ✅ Font Awesome y Google Fonts
- ✅ Diseño responsive

### Módulos
1. **Productos**: Gestión completa de catálogo
2. **Ventas**: Registro y seguimiento de transacciones
3. **Inventario**: Control de stock por ubicación
4. **Logística**: Gestión de envíos y traslados
5. **Chat IA**: Asistente inteligente para consultas y reportes

## 📋 Requisitos

- Python 3.8+
- API Key de OpenAI
- Node.js (opcional, para desarrollo)

## 🔧 Instalación

### 1. Clonar o descargar el proyecto

```bash
cd dashboard_ai
```

### 2. Configurar Backend

```bash
cd backend

# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# En Windows:
venv\Scripts\activate
# En Linux/Mac:
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt
```

### 3. Configurar Variables de Entorno

```bash
# Copiar archivo de ejemplo
cp .env.example .env

# Editar .env y agregar tu API Key de OpenAI
# OPENAI_API_KEY=sk-tu-api-key-aqui
```

### 4. Iniciar el servidor

```bash
# Asegúrate de estar en la carpeta backend
python main.py
```

El servidor estará disponible en: `http://localhost:8000`

## 🎯 Uso del Chat IA

El chat IA puede realizar múltiples operaciones mediante lenguaje natural:

### Ejemplos de Consultas:

**Consultas básicas:**
```
- "Muestra todos los productos"
- "¿Cuántos productos tenemos?"
- "Lista las ventas de hoy"
```

**Consultas con filtros:**
```
- "Productos con stock menor a 10"
- "Ventas del cliente Juan Pérez"
- "Productos de categoría Electrónica"
```

**Reportes y análisis:**
```
- "Reporte de ventas del último mes"
- "Productos más vendidos"
- "Total de ventas por categoría"
- "Inventario por ubicación"
```

**Operaciones CRUD:**
```
- "Crea un producto llamado Mouse Gamer a $45 con stock de 30 en categoría Accesorios"
- "Registra una venta de 5 unidades del producto 1 para cliente María"
```

**Análisis avanzado:**
```
- "¿Qué productos necesitan reabastecimiento?"
- "Compara ventas del mes actual vs mes anterior"
- "Productos sin ventas en los últimos 30 días"
```

## 🗄️ Estructura de Base de Datos

### Tabla: productos
- id (INTEGER PRIMARY KEY)
- nombre (TEXT)
- descripcion (TEXT)
- precio (REAL)
- stock (INTEGER)
- categoria (TEXT)
- fecha_creacion (TIMESTAMP)

### Tabla: ventas
- id (INTEGER PRIMARY KEY)
- producto_id (INTEGER FK)
- cantidad (INTEGER)
- total (REAL)
- cliente (TEXT)
- fecha_venta (TIMESTAMP)

### Tabla: inventario
- id (INTEGER PRIMARY KEY)
- producto_id (INTEGER FK)
- ubicacion (TEXT)
- cantidad (INTEGER)
- fecha_actualizacion (TIMESTAMP)

### Tabla: logistica
- id (INTEGER PRIMARY KEY)
- producto_id (INTEGER FK)
- tipo (TEXT)
- origen (TEXT)
- destino (TEXT)
- cantidad (INTEGER)
- estado (TEXT)
- fecha_envio (TIMESTAMP)

## 📡 API Endpoints

### Estadísticas
- `GET /api/stats` - Obtener estadísticas generales

### Productos
- `GET /api/productos` - Listar todos los productos
- `POST /api/productos` - Crear nuevo producto

### Ventas
- `GET /api/ventas` - Listar todas las ventas
- `POST /api/ventas` - Registrar nueva venta

### Inventario
- `GET /api/inventario` - Listar inventario

### Logística
- `GET /api/logistica` - Listar movimientos logísticos

### Chat IA
- `POST /api/chat` - Enviar mensaje al asistente IA
  ```json
  {
    "message": "Muestra todos los productos",
    "context": "optional context"
  }
  ```

## 🤖 Cómo Funciona el Chat IA

1. **Recibe consulta del usuario** en lenguaje natural
2. **Analiza la intención** usando GPT-4
3. **Genera SQL dinámicamente** basado en el esquema de BD
4. **Ejecuta la consulta** de forma segura
5. **Formatea la respuesta** para mostrar en UI
6. **Detecta tipo de operación**: SELECT, INSERT, UPDATE, DELETE
7. **Retorna datos** en formato tabla o texto

### Ventajas:
- ✅ No necesitas escribir SQL manualmente
- ✅ Consultas complejas en lenguaje natural
- ✅ Generación automática de reportes
- ✅ Procedimientos almacenados dinámicos
- ✅ Aprendizaje del esquema de BD
- ✅ Respuestas contextualizadas

## 🎨 Personalización

### Cambiar colores del tema:
Edita el archivo `frontend/templates/index.html` en la sección de estilos:
```css
.gradient-bg {
    background: linear-gradient(135deg, #TU-COLOR-1 0%, #TU-COLOR-2 100%);
}
```

### Agregar nuevas tablas:
1. Modifica `init_db()` en `backend/main.py`
2. El chat IA automáticamente aprenderá el nuevo esquema
3. Crea endpoints si necesitas operaciones específicas

## 🔐 Seguridad

- Las consultas SQL son generadas por IA pero ejecutadas con validación
- Se recomienda implementar autenticación para producción
- Usar variables de entorno para credenciales
- Implementar rate limiting en endpoints de IA

## 🚀 Despliegue en Producción

### Backend:
```bash
# Usar Gunicorn
pip install gunicorn
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

### Base de datos:
Para producción, reemplazar SQLite por PostgreSQL o MySQL:
```python
# En main.py, cambiar:
DATABASE_URL = "postgresql://user:password@localhost/dbname"
```

## 📝 Próximas Mejoras

- [ ] Autenticación y autorización (JWT)
- [ ] Roles y permisos de usuario
- [ ] Exportar reportes a PDF/Excel
- [ ] Gráficas interactivas con Chart.js
- [ ] Notificaciones en tiempo real
- [ ] Sistema de auditoría
- [ ] Dashboard personalizable
- [ ] Integración con APIs externas

## 🐛 Troubleshooting

**Error: OpenAI API Key inválida**
- Verifica que tu `.env` tenga la API key correcta
- Asegúrate de tener créditos en tu cuenta OpenAI

**Error: No se conecta al backend**
- Verifica que el servidor esté corriendo en `http://localhost:8000`
- Revisa la consola del navegador para errores CORS

**Error: Base de datos no se crea**
- Asegúrate de tener permisos de escritura en la carpeta `database/`
- Verifica que SQLite esté instalado

## 📄 Licencia

Este proyecto es de código abierto y está disponible bajo licencia MIT.

## 👨‍💻 Autor

Desarrollado con ❤️ usando FastAPI, OpenAI y Tailwind CSS

---

**¿Necesitas ayuda?** Abre un issue o contacta al desarrollador.
