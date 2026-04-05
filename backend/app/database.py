import sqlite3
from typing import Any, Dict, List
from fastapi import HTTPException
from app.config import DB_PATH


def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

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

    cursor.execute("SELECT COUNT(*) FROM productos")
    if cursor.fetchone()[0] == 0:
        productos_ejemplo = [
            ("Leche Entera 1L", "Leche fresca entera 1 litro", 1.50, 100, "Lácteos"),
            ("Pan Baget", "Pan francés baget", 0.80, 50, "Panadería"),
            ("Huevos Docena", "Huevos frescos docena", 2.50, 80, "Huevos"),
            ("Arroz 1kg", "Arroz blanco-grano largo 1kg", 1.20, 120, "Granos"),
            ("Fideos Spaghetti 500g", "Fideos spaghetti marca popular", 0.90, 60, "Pastas"),
            ("Aceite Vegetal 1L", "Aceite de cocina vegetal 1L", 3.50, 40, "Aceites"),
            ("Azúcar 1kg", "Azúcar blanca refinada 1kg", 1.10, 90, "Endulzantes"),
            ("Café 250g", "Café molido tipo instantáneo", 4.50, 30, "Bebidas"),
            ("Gaseosa 2L", "Bebida gaseosa sabor cola 2L", 2.00, 75, "Bebidas"),
            ("Agua Mineral 500ml", "Agua mineral sin gas 500ml", 0.70, 200, "Bebidas"),
            ("Cerveza 6 Unidades", "Cerveza rubia 6 unidades lata", 7.50, 25, "Bebidas Alcohólicas"),
            ("Vino Tinto 750ml", "Vino tinto reserva 750ml", 8.00, 15, "Bebidas Alcohólicas"),
            ("Papel Higiénico 4 Rollos", "Papel higiénico doble hoja", 2.80, 100, "Higiene"),
            ("Jabón de Baño", "Jabón de tocador antibacterial", 1.50, 80, "Higiene"),
            ("Shampoo 400ml", "Shampoo para cabello regular", 3.80, 45, "Higiene"),
            ("Pasta Dental", "Pasta dental/flúor 100g", 2.20, 60, "Higiene"),
            ("Cereal Matinal 500g", "Cereal flakes sabor miel 500g", 4.00, 35, "Cereales"),
            ("Galletas Chocolate", "Galletas con chispas de chocolate", 1.80, 70, "Galletas"),
            ("Papa Frita Bolsa", "Papas fritas saladas bolsa 150g", 2.00, 55, "Snacks"),
            ("Maní Salado 200g", "Maní tostado salado 200g", 2.50, 40, "Snacks"),
            ("Chocolate Tableta", "Chocolate con lechetableta 100g", 1.90, 65, "Confitería"),
            ("Caramelos Menta", "Caramelos sabor menta caja", 1.20, 90, "Confitería"),
            ("Pollo Entero", "Pollo entero fresco kg", 5.50, 20, "Carnes"),
            ("Carne Molida 500g", "Carne molida de res 500g", 4.80, 25, "Carnes"),
            ("Hamburguesas 4 unidades", "Hamburguesas prefabricadas 4u", 5.00, 30, "Carnes"),
            ("Salchichas 12 unidades", "Salchichas tipo viena 12u", 3.50, 35, "Carnes"),
            ("Pescado Filete 500g", "Filé de merluza 500g", 6.50, 15, "Pescados"),
            ("Papas 1kg", "Papas kuningas 1kg", 1.30, 80, "Verduras"),
            ("Cebollas 1kg", "Cebollas blanca 1kg", 0.90, 70, "Verduras"),
            ("Tomates 1kg", "Tomates frescos 1kg", 1.40, 60, "Verduras"),
            ("Zanahorias 1kg", "Zanahorias frescas 1kg", 1.00, 50, "Verduras"),
            ("Lechuga 1 unidad", "Lechuga criolla unidad", 1.20, 40, "Verduras"),
            ("Plátanos 1kg", "Plátanos maduros 1kg", 1.60, 65, "Frutas"),
            ("Manzanas 1kg", "Manzasanas rojas 1kg", 3.00, 45, "Frutas"),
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

        ventas_ejemplo = [
            (1, 2, 2599.98, "Empresa ABC"),
            (2, 5, 399.95, "Juan Pérez"),
            (3, 3, 449.97, "María García"),
        ]
        cursor.executemany(
            "INSERT INTO ventas (producto_id, cantidad, total, cliente) VALUES (?, ?, ?, ?)",
            ventas_ejemplo,
        )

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


def get_db_schema() -> str:
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT sql FROM sqlite_master WHERE type='table'")
    schema = cursor.fetchall()

    conn.close()
    return "\n".join([s[0] for s in schema if s[0]])


def execute_query(query: str, params: tuple = ()) -> List[Dict[str, Any]]:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    try:
        cursor.execute(query, params)

        if query.strip().upper().startswith("SELECT"):
            rows = cursor.fetchall()
            result = [dict(row) for row in rows]
        else:
            conn.commit()
            result = [{"affected_rows": cursor.rowcount, "message": "Operación exitosa"}]

        conn.close()
        return result
    except Exception as e:
        conn.close()
        raise HTTPException(status_code=400, detail=f"Error en query: {str(e)}")