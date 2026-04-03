"""
Script de testing para la API del Dashboard
Ejecutar: python test_api.py
"""

import requests
import json
from datetime import datetime

BASE_URL = "http://localhost:8000/api"

def print_response(title, response):
    """Función auxiliar para imprimir respuestas"""
    print(f"\n{'='*60}")
    print(f"📊 {title}")
    print(f"{'='*60}")
    print(f"Status Code: {response.status_code}")
    if response.status_code == 200:
        try:
            data = response.json()
            print(json.dumps(data, indent=2, ensure_ascii=False))
        except:
            print(response.text)
    else:
        print(f"Error: {response.text}")
    print()

def test_stats():
    """Test del endpoint de estadísticas"""
    response = requests.get(f"{BASE_URL}/stats")
    print_response("Estadísticas Generales", response)
    return response.status_code == 200

def test_productos():
    """Test del endpoint de productos"""
    print("\n🔹 Test: Listar Productos")
    response = requests.get(f"{BASE_URL}/productos")
    print_response("Lista de Productos", response)
    
    print("\n🔹 Test: Crear Producto")
    nuevo_producto = {
        "nombre": "Producto Test",
        "descripcion": "Producto de prueba automática",
        "precio": 99.99,
        "stock": 100,
        "categoria": "Testing"
    }
    response = requests.post(f"{BASE_URL}/productos", json=nuevo_producto)
    print_response("Producto Creado", response)
    
    return response.status_code == 200

def test_ventas():
    """Test del endpoint de ventas"""
    print("\n🔹 Test: Listar Ventas")
    response = requests.get(f"{BASE_URL}/ventas")
    print_response("Lista de Ventas", response)
    
    return response.status_code == 200

def test_inventario():
    """Test del endpoint de inventario"""
    response = requests.get(f"{BASE_URL}/inventario")
    print_response("Inventario", response)
    return response.status_code == 200

def test_logistica():
    """Test del endpoint de logística"""
    response = requests.get(f"{BASE_URL}/logistica")
    print_response("Logística", response)
    return response.status_code == 200

def test_chat():
    """Test del endpoint de chat IA"""
    print("\n🔹 Test: Chat IA - Consultas Varias")
    
    consultas = [
        "Muestra todos los productos",
        "¿Cuántos productos tenemos en total?",
        "Productos con stock bajo",
        "Top 3 productos más caros",
    ]
    
    for consulta in consultas:
        print(f"\n💬 Consulta: '{consulta}'")
        response = requests.post(
            f"{BASE_URL}/chat",
            json={"message": consulta}
        )
        print_response(f"Respuesta Chat", response)
        
        if response.status_code != 200:
            return False
    
    return True

def run_all_tests():
    """Ejecutar todos los tests"""
    print("\n" + "="*60)
    print("🚀 INICIANDO TESTS DE LA API")
    print("="*60)
    print(f"Timestamp: {datetime.now()}")
    print(f"Base URL: {BASE_URL}")
    
    tests = [
        ("Estadísticas", test_stats),
        ("Productos", test_productos),
        ("Ventas", test_ventas),
        ("Inventario", test_inventario),
        ("Logística", test_logistica),
        ("Chat IA", test_chat),
    ]
    
    results = []
    for name, test_func in tests:
        try:
            print(f"\n{'*'*60}")
            print(f"⚡ Ejecutando Test: {name}")
            print(f"{'*'*60}")
            result = test_func()
            results.append((name, result))
            status = "✅ PASS" if result else "❌ FAIL"
            print(f"\n{status} - Test {name}")
        except Exception as e:
            results.append((name, False))
            print(f"\n❌ ERROR - Test {name}: {str(e)}")
    
    # Resumen final
    print("\n" + "="*60)
    print("📋 RESUMEN DE TESTS")
    print("="*60)
    
    total = len(results)
    passed = sum(1 for _, result in results if result)
    failed = total - passed
    
    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {name}")
    
    print(f"\n{'='*60}")
    print(f"Total: {total} | Pasados: {passed} | Fallidos: {failed}")
    print(f"Porcentaje de éxito: {(passed/total)*100:.1f}%")
    print("="*60)

if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════════════╗
    ║           DASHBOARD IA - TEST SUITE                      ║
    ║                                                          ║
    ║  Asegúrate de que el servidor esté corriendo en:        ║
    ║  http://localhost:8000                                   ║
    ╚══════════════════════════════════════════════════════════╝
    """)
    
    input("Presiona Enter para continuar...")
    
    try:
        run_all_tests()
    except KeyboardInterrupt:
        print("\n\n⚠️  Tests interrumpidos por el usuario")
    except Exception as e:
        print(f"\n\n❌ Error fatal: {str(e)}")
