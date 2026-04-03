import random
import sqlite3
from pathlib import Path
from datetime import datetime, timedelta

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR.parent / "database" / "dashboard.db"

NOMBRES_PRODUCTOS = [
    ("Leche Entera 1L", "Leche fresca entera 1 litro", 1.50, "Lácteos"),
    ("Pan Baget", "Pan francés baget", 0.80, "Panadería"),
    ("Huevos Docena", "Huevos frescos docena", 2.50, "Huevos"),
    ("Arroz 1kg", "Arroz blanco-grano largo 1kg", 1.20, "Granos"),
    ("Fideos Spaghetti 500g", "Fideos spaghetti marca popular", 0.90, "Pastas"),
    ("Aceite Vegetal 1L", "Aceite de cocina vegetal 1L", 3.50, "Aceites"),
    ("Azúcar 1kg", "Azúcar blanca refinada 1kg", 1.10, "Endulzantes"),
    ("Café 250g", "Café molido tipo instantáneo", 4.50, "Bebidas"),
    ("Gaseosa 2L", "Bebida gaseosa sabor cola 2L", 2.00, "Bebidas"),
    ("Agua Mineral 500ml", "Agua mineral sin gas 500ml", 0.70, "Bebidas"),
    (
        "Cerveza 6 Unidades",
        "Cerveza rubia 6 unidades lata",
        7.50,
        "Bebidas Alcohólicas",
    ),
    ("Vino Tinto 750ml", "Vino tinto reserva 750ml", 8.00, "Bebidas Alcohólicas"),
    ("Papel Higiénico 4 Rollos", "Papel higiénico doble hoja", 2.80, "Higiene"),
    ("Jabón de Baño", "Jabón de tocador antibacterial", 1.50, "Higiene"),
    ("Shampoo 400ml", "Shampoo para cabello regular", 3.80, "Higiene"),
    ("Pasta Dental", "Pasta dental/flúor 100g", 2.20, "Higiene"),
    ("Cereal Matinal 500g", "Cereal flakes sabor miel 500g", 4.00, "Cereales"),
    ("Galletas Chocolate", "Galletas con chispas de chocolate", 1.80, "Galletas"),
    ("Papa Frita Bolsa", "Papas fritas saladas bolsa 150g", 2.00, "Snacks"),
    ("Maní Salado 200g", "Maní tostado salado 200g", 2.50, "Snacks"),
    ("Chocolate Tableta", "Chocolate con lechetableta 100g", 1.90, "Confitería"),
    ("Caramelos Menta", "Caramelos sabor menta caja", 1.20, "Confitería"),
    ("Pollo Entero", "Pollo entero fresco kg", 5.50, "Carnes"),
    ("Carne Molida 500g", "Carne molida de res 500g", 4.80, "Carnes"),
    ("Hamburguesas 4 unidades", "Hamburguesas prefabricadas 4u", 5.00, "Carnes"),
    ("Salchichas 12 unidades", "Salchichas tipo viena 12u", 3.50, "Carnes"),
    ("Pescado Filete 500g", "Filé de merluza 500g", 6.50, "Pescados"),
    ("Papas 1kg", "Papas kuningas 1kg", 1.30, "Verduras"),
    ("Cebollas 1kg", "Cebollas blanca 1kg", 0.90, "Verduras"),
    ("Tomates 1kg", "Tomates frescos 1kg", 1.40, "Verduras"),
    ("Zanahorias 1kg", "Zanahorias frescas 1kg", 1.00, "Verduras"),
    ("Lechuga 1 unidad", "Lechuga criolla unidad", 1.20, "Verduras"),
    ("Plátanos 1kg", "Plátanos maduros 1kg", 1.60, "Frutas"),
    ("Manzana 1kg", "Manzana roja 1kg", 3.00, "Frutas"),
    ("Naranja 1kg", "Naranja valencia 1kg", 2.00, "Frutas"),
    ("Uvas 500g", "Uvas verdes sin semillas 500g", 4.50, "Frutas"),
    ("Limón 1kg", "Limón amarillo 1kg", 1.80, "Frutas"),
    ("Yogur Fresco 500ml", "Yogur natural Entero 500ml", 2.80, "Lácteos"),
    ("Queso Fresco 400g", "Queso fresco de venta 400g", 5.00, "Lácteos"),
    ("Mantequilla 250g", "Mantequilla con sal 250g", 3.20, "Lácteos"),
    ("Helado 1L", "Helado sabores variados 1L", 6.00, "Congelados"),
    ("Pizza Congelada", "Pizza precocida grande", 5.50, "Congelados"),
    ("Atún Lata 170g", "Atún en agua lata 170g", 2.30, "Enlatados"),
    ("Sardina Lata", "Sardina en tomate lata", 1.80, "Enlatados"),
    ("Sopa Instantánea", "Sopa instantánea sobre 60g", 1.00, "Pastas"),
    ("Salsa Tomate 400g", "Salsa de tomate 400g", 1.70, "Salsas"),
    ("Mayonesa 400g", "Mayonesa pote 400g", 3.20, "Salsas"),
    ("Ketchup 400g", "Ketchup pote 400g", 2.50, "Salsas"),
    ("Mermelada Fresa 300g", "Mermelada fresa 300g", 2.80, "Endulzantes"),
    ("Miel 500g", "Miel de abeja 500g", 8.50, "Endulzantes"),
]

NOMBRES_CLIENTES = [
    "Juan Pérez",
    "María García",
    "Carlos López",
    "Ana Martínez",
    "Luis Rodríguez",
    "Sofia Hernández",
    "Miguel Torres",
    "Isabel Rivera",
    "José Morales",
    "Carmen Castro",
    "Fernando Soto",
    "Patricia Núñez",
    "Alejandro Vega",
    "Claudia Jiménez",
    "Roberto Díaz",
    "Lorena Vargas",
    "Diego Herrera",
    "Gabriela Aguilar",
    "Ricardo Romero",
    "Andrea Castillo",
    "Francisco Ortega",
    "Daniela Medina",
    "Carlos Guzmán",
    "Sandra Estrada",
    "Marco Alvarado",
    "Adriana Reyes",
    "Sergio Ramos",
    "Natalia Luna",
    "Jesús Caballero",
    "Verónica Fuentes",
]
UBICACIONES = [
    "Pasillo 1",
    "Pasillo 2",
    "Pasillo 3",
    "Pasillo 4",
    "Bodega A",
    "Bodega B",
    "Refrigerador 1",
    "Refrigerador 2",
]
TIPOS_LOGISTICA = ["Entrada", "Salida", "Transferencia"]
ESTADOS = ["Pendiente", "En tránsito", "Entregado"]


class Factory:
    def __init__(self, db_path):
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory = sqlite3.Row
        self.cursor = self.conn.cursor()

    def close(self):
        self.conn.close()

    def crear_productos(self, cantidad=50):
        productos = []
        for i in range(cantidad):
            if i < len(NOMBRES_PRODUCTOS):
                nombre, desc, precio, cat = NOMBRES_PRODUCTOS[i]
            else:
                nombre = f"Producto {i + 1}"
                desc = f"Descripción del producto {i + 1}"
                precio = round(random.uniform(0.5, 20.0), 2)
                cat = random.choice(
                    ["Lácteos", "Bebidas", "Snacks", "Higiene", "Carnes"]
                )

            stock = random.randint(0, 200)
            productos.append((nombre, desc, precio, stock, cat))

        self.cursor.executemany(
            "INSERT INTO productos (nombre, descripcion, precio, stock, categoria) VALUES (?, ?, ?, ?, ?)",
            productos,
        )
        self.conn.commit()
        return len(productos)

    def crear_ventas(self, cantidad=100):
        self.cursor.execute("SELECT id, precio FROM productos")
        productos = self.cursor.fetchall()

        if not productos:
            print("No hay productos disponibles. Crea productos primero.")
            return 0

        ventas = []
        today = datetime.now()

        for _ in range(cantidad):
            producto = random.choice(productos)
            producto_id = producto["id"]
            cantidad_vendida = random.randint(1, 10)
            total = round(producto["precio"] * cantidad_vendida, 2)
            cliente = random.choice(NOMBRES_CLIENTES)
            fecha = (today - timedelta(days=random.randint(0, 90))).strftime(
                "%Y-%m-%d %H:%M:%S"
            )

            ventas.append((producto_id, cantidad_vendida, total, cliente, fecha))

            self.cursor.execute(
                "UPDATE productos SET stock = stock - ? WHERE id = ?",
                (cantidad_vendida, producto_id),
            )

        self.cursor.executemany(
            "INSERT INTO ventas (producto_id, cantidad, total, cliente, fecha_venta) VALUES (?, ?, ?, ?, ?)",
            ventas,
        )
        self.conn.commit()
        return len(ventas)

    def crear_inventario(self):
        self.cursor.execute("SELECT id FROM productos")
        productos = self.cursor.fetchall()

        inventario = []
        for producto in productos:
            ubicacion = random.choice(UBICACIONES)
            cantidad = random.randint(10, 150)
            inventario.append((producto["id"], ubicacion, cantidad))

        self.cursor.executemany(
            "INSERT INTO inventario (producto_id, ubicacion, cantidad) VALUES (?, ?, ?)",
            inventario,
        )
        self.conn.commit()
        return len(inventario)

    def crear_logistica(self, cantidad=50):
        self.cursor.execute("SELECT id FROM productos")
        productos = self.cursor.fetchall()

        if not productos:
            print("No hay productos disponibles.")
            return 0

        logistica = []
        today = datetime.now()

        for _ in range(cantidad):
            producto = random.choice(productos)
            tipo = random.choice(TIPOS_LOGISTICA)
            origen = random.choice(UBICACIONES)
            destino = random.choice(UBICACIONES)
            cantidad_prod = random.randint(5, 50)
            estado = random.choice(ESTADOS)
            fecha = (today - timedelta(days=random.randint(0, 30))).strftime(
                "%Y-%m-%d %H:%M:%S"
            )

            logistica.append(
                (producto["id"], tipo, origen, destino, cantidad_prod, estado, fecha)
            )

        self.cursor.executemany(
            "INSERT INTO logistica (producto_id, tipo, origen, destino, cantidad, estado, fecha_envio) VALUES (?, ?, ?, ?, ?, ?, ?)",
            logistica,
        )
        self.conn.commit()
        return len(logistica)


def seed_all():
    print("=" * 50)
    print("SEEDER DE DATOS - MINIMARKET")
    print("=" * 50)

    factory = Factory(DATABASE_PATH)

    print("\n1. Limpiando tablas existentes...")
    factory.cursor.execute("DELETE FROM logistica")
    factory.cursor.execute("DELETE FROM inventario")
    factory.cursor.execute("DELETE FROM ventas")
    factory.cursor.execute("DELETE FROM productos")
    factory.conn.commit()
    print("   [OK] Tablas limpiadas")

    print("\n2. Creando productos...")
    num_productos = factory.crear_productos(len(NOMBRES_PRODUCTOS))
    print(f"   [OK] {num_productos} productos creados")

    print("\n3. Creando ventas...")
    num_ventas = factory.crear_ventas(150)
    print(f"   [OK] {num_ventas} ventas creadas")

    print("\n4. Creando inventario...")
    num_inventario = factory.crear_inventario()
    print(f"   [OK] {num_inventario} registros de inventario creados")

    print("\n5. Creando logística...")
    num_logistica = factory.crear_logistica(50)
    print(f"   [OK] {num_logistica} registros logísticos creados")

    factory.close()

    print("\n" + "=" * 50)
    print("SEED COMPLETADO EXITOSAMENTE")
    print("=" * 50)
    print(f"Total: {num_productos} productos, {num_ventas} ventas")
    print(f"       {num_inventario} inventario, {num_logistica} logística")


if __name__ == "__main__":
    seed_all()
