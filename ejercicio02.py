def buscar_ciudad_fuerza_bruta(lista_ciudades, ciudad_buscar):
    # Recorremos secuencialmente toda la lista (Fuerza Bruta)
    for ciudad in lista_ciudades:
        if ciudad.strip().lower() == ciudad_buscar.strip().lower():
            return True  # Encontrada
    return False  # No encontrada
# --- Bloque Principal ---
print("\n--- EJERCICIO 2: REGISTRO Y BÚSQUEDA DE CIUDADES ---")
try:
    n = int(input("¿Cuántas ciudades desea registrar?: "))
    ciudades = []
    
    for i in range(n):
        ciudad = input(f"Ingrese la ciudad [{i+1}]: ")
        ciudades.append(ciudad)
    ciudad_a_buscar = input("\nIngrese la ciudad que desea buscar: ")
    # Ejecución del algoritmo
    encontrado = buscar_ciudad_fuerza_bruta(ciudades, ciudad_a_buscar)
    if encontrado:
        print(f"Éxito: La ciudad '{ciudad_a_buscar}' SÍ se encuentra en el registro.")
    else:
        print(f"Error: La ciudad '{ciudad_a_buscar}' NO fue encontrada.")
except ValueError:
    print("Por favor, ingrese un número válido para la cantidad de ciudades.")