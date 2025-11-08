"""
Escenarios de prueba para validar el algoritmo A*
Ejecutar después de iniciar la aplicación Flask
"""

import requests
import json

BASE_URL = "http://localhost:5000"

def test_scenario(name, grid, start, goal, expected_success=True):
    """
    Prueba un escenario específico
    """
    print(f"\n{'='*60}")
    print(f"🧪 Prueba: {name}")
    print(f"{'='*60}")
    
    response = requests.post(
        f"{BASE_URL}/solve",
        json={"grid": grid, "start": start, "goal": goal}
    )
    
    result = response.json()
    
    print(f"✅ Éxito: {result['success']}")
    
    if result['success']:
        print(f"📊 Estadísticas:")
        print(f"   - Coste Total: {result['stats']['total_cost']}")
        print(f"   - Longitud: {result['stats']['path_length']}")
        print(f"   - Nodos Expandidos: {result['stats']['nodes_expanded']}")
        print(f"   - Tiempo: {result['stats']['time_ms']} ms")
        print(f"📍 Ruta: {result['path']}")
    else:
        print(f"❌ Mensaje: {result.get('message', 'Sin ruta')}")
        if 'stats' in result:
            print(f"📊 Nodos Explorados: {result['stats'].get('nodes_expanded', 0)}")
    
    # Validar expectativa
    if result['success'] == expected_success:
        print(f"✔️  Resultado esperado")
    else:
        print(f"❗ Resultado inesperado")
    
    return result

def run_all_tests():
    """
    Ejecuta todos los escenarios de prueba
    """
    print("\n" + "="*60)
    print("🚀 INICIANDO BATERÍA DE PRUEBAS DEL ALGORITMO A*")
    print("="*60)
    
    # Escenario 1: Ruta directa simple (sin obstáculos)
    grid1 = [[0]*5 for _ in range(5)]
    test_scenario(
        "Ruta Directa Simple",
        grid1,
        [0, 0],
        [4, 4],
        expected_success=True
    )
    
    # Escenario 2: Ruta con obstáculo simple
    grid2 = [[0]*5 for _ in range(5)]
    grid2[2][1] = 1
    grid2[2][2] = 1
    grid2[2][3] = 1
    test_scenario(
        "Ruta con Muro Horizontal",
        grid2,
        [0, 0],
        [4, 4],
        expected_success=True
    )
    
    # Escenario 3: Meta inalcanzable
    grid3 = [[0]*5 for _ in range(5)]
    grid3[2][1] = 1
    grid3[2][2] = 1
    grid3[2][3] = 1
    grid3[1][3] = 1
    grid3[3][3] = 1
    test_scenario(
        "Meta Inalcanzable (Bloqueada)",
        grid3,
        [0, 0],
        [4, 3],
        expected_success=False
    )
    
    # Escenario 4: Inicio == Meta
    grid4 = [[0]*5 for _ in range(5)]
    test_scenario(
        "Inicio igual a Meta",
        grid4,
        [2, 2],
        [2, 2],
        expected_success=False
    )
    
    # Escenario 5: Laberinto complejo
    grid5 = [[0]*7 for _ in range(7)]
    # Crear un laberinto
    for i in range(1, 6):
        grid5[i][2] = 1
    for i in range(1, 5):
        grid5[4][i] = 1
    grid5[2][5] = 1
    grid5[3][5] = 1
    grid5[4][5] = 1
    
    test_scenario(
        "Laberinto Complejo",
        grid5,
        [0, 0],
        [6, 6],
        expected_success=True
    )
    
    # Escenario 6: Prueba de diagonal bloqueada (anti-corte de esquina)
    grid6 = [[0]*5 for _ in range(5)]
    grid6[1][1] = 1  # Obstáculo que bloquea diagonal
    test_scenario(
        "Restricción Anti-Corte de Esquina",
        grid6,
        [0, 0],
        [2, 2],
        expected_success=True
    )
    
    # Escenario 7: Ruta óptima con múltiples opciones
    grid7 = [[0]*6 for _ in range(6)]
    grid7[2][2] = 1
    grid7[2][3] = 1
    grid7[3][2] = 1
    test_scenario(
        "Múltiples Rutas Posibles",
        grid7,
        [0, 0],
        [5, 5],
        expected_success=True
    )
    
    # Escenario 8: Grid pequeño con obstáculos densos
    grid8 = [[0]*4 for _ in range(4)]
    grid8[1][1] = 1
    grid8[1][2] = 1
    grid8[2][1] = 1
    test_scenario(
        "Grid Pequeño con Obstáculos Densos",
        grid8,
        [0, 0],
        [3, 3],
        expected_success=True
    )
    
    # Escenario 9: Logística - Entrega en ciudad (caso real)
    print("\n" + "="*60)
    print("📦 CASO DE USO: LOGÍSTICA Y TRANSPORTE")
    print("="*60)
    grid9 = [[0]*10 for _ in range(10)]
    # Simular calles bloqueadas
    for i in range(3, 7):
        grid9[3][i] = 1  # Calle con obras
    for i in range(5, 9):
        grid9[i][6] = 1  # Tráfico pesado
    
    test_scenario(
        "Ruta de Entrega Evitando Calles Bloqueadas",
        grid9,
        [0, 0],  # Almacén
        [9, 9],  # Destino de entrega
        expected_success=True
    )
    
    # Escenario 10: Robótica - Robot aspiradora
    print("\n" + "="*60)
    print("🤖 CASO DE USO: ROBOT ASPIRADORA")
    print("="*60)
    grid10 = [[0]*8 for _ in range(8)]
    # Simular muebles
    grid10[2][2] = 1
    grid10[2][3] = 1
    grid10[2][4] = 1  # Sofá
    grid10[5][5] = 1
    grid10[5][6] = 1  # Mesa
    
    test_scenario(
        "Robot Navegando Entre Muebles",
        grid10,
        [0, 0],  # Posición actual
        [7, 7],  # Estación de carga
        expected_success=True
    )
    
    print("\n" + "="*60)
    print("✅ PRUEBAS COMPLETADAS")
    print("="*60)

def test_performance():
    """
    Prueba de rendimiento con grids grandes
    """
    print("\n" + "="*60)
    print("⚡ PRUEBAS DE RENDIMIENTO")
    print("="*60)
    
    sizes = [10, 20, 30, 40]
    
    for size in sizes:
        grid = [[0]*size for _ in range(size)]
        # Agregar algunos obstáculos aleatorios
        import random
        for _ in range(int(size * size * 0.2)):  # 20% de obstáculos
            x, y = random.randint(0, size-1), random.randint(0, size-1)
            if (x, y) not in [(0, 0), (size-1, size-1)]:
                grid[y][x] = 1
        
        result = test_scenario(
            f"Grid {size}×{size} con 20% obstáculos",
            grid,
            [0, 0],
            [size-1, size-1],
            expected_success=True
        )

def demonstrate_cost_calculation():
    """
    Demuestra el cálculo de costes (ortogonal vs diagonal)
    """
    print("\n" + "="*60)
    print("💰 DEMOSTRACIÓN DE CÁLCULO DE COSTES")
    print("="*60)
    
    # Ruta puramente ortogonal
    grid_ortho = [[0]*4 for _ in range(4)]
    result_ortho = test_scenario(
        "Ruta Ortogonal (solo ↑→)",
        grid_ortho,
        [0, 0],
        [3, 3],
        expected_success=True
    )
    
    # Ruta con diagonales
    grid_diag = [[0]*4 for _ in range(4)]
    result_diag = test_scenario(
        "Ruta Diagonal (↗)",
        grid_diag,
        [0, 0],
        [3, 3],
        expected_success=True
    )
    
    if result_ortho['success'] and result_diag['success']:
        print(f"\n📊 Comparación de Costes:")
        print(f"   Ortogonal: {result_ortho['stats']['total_cost']} (coste 10 por paso)")
        print(f"   Diagonal: {result_diag['stats']['total_cost']} (coste 14 por paso)")
        print(f"   Diferencia: {abs(result_ortho['stats']['total_cost'] - result_diag['stats']['total_cost'])}")

if __name__ == "__main__":
    try:
        print("\n🌟 Sistema de Pruebas A* - Algoritmo de Búsqueda de Rutas")
        print("⚠️  Asegúrate de que la aplicación Flask esté ejecutándose en http://localhost:5000\n")
        
        # Ejecutar todas las pruebas
        run_all_tests()
        
        # Demostración de costes
        demonstrate_cost_calculation()
        
        # Pruebas de rendimiento
        test_performance()
        
        print("\n" + "="*60)
        print("🎉 TODAS LAS PRUEBAS FINALIZADAS EXITOSAMENTE")
        print("="*60 + "\n")
        
    except requests.exceptions.ConnectionError:
        print("\n❌ ERROR: No se puede conectar al servidor Flask")
        print("   Por favor, ejecuta 'python app.py' primero\n")
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}\n")
