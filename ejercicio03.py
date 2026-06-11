import random

def analizar_calificaciones():
    print("\n--- EJERCICIO 3: ANÁLISIS DE CALIFICACIONES ---")
    print("1. Registrar manualmente")
    print("2. Generar de forma aleatoria")
    opcion = input("Seleccione una opción (1 o 2): ")
    
    calificaciones = []
    total_notas = 45
    
    if opcion == "1":
        print(f"Ingrese las {total_notas} calificaciones (rango 0-20):")
        while len(calificaciones) < total_notas:
            try:
                nota = int(input(f"Nota [{len(calificaciones)+1}]: "))
                if 0 <= nota <= 20:
                    calificaciones.append(nota)
                else:
                    print("La nota debe estar entre 0 y 20.")
            except ValueError:
                print("Entrada inválida. Ingrese un número entero.")
    else:
        # Generación aleatoria usando list comprehension
        calificaciones = [random.randint(0, 20) for _ in range(total_notas)]
        print(f"\nCalificaciones generadas automáticamente:\n{calificaciones}")

    # --- Procesamiento por Fuerza Bruta ---
    # Inicializamos con valores extremos para comparar uno a uno
    nota_mayor = -1
    nota_menor = 21
    suma_total = 0
    
    # Diccionario o lista para las ocurrencias (frecuencias del 0 al 20)
    frecuencias = {i: 0 for i in range(21)}
    
    for nota in calificaciones:
        # Evaluar mayor
        if nota > nota_mayor:
            nota_mayor = nota
        # Evaluar menor
        if nota < nota_menor:
            nota_menor = nota
        # Acumular para promedio
        suma_total += nota
        # Contar ocurrencia
        frecuencias[nota] += 1
        
    promedio = suma_total / total_notas

    # --- Mostrar Resultados ---
    print("\n================ RESULTADOS ================")
    print(f"Calificación Mayor : {nota_mayor}")
    print(f"Calificación Menor : {nota_menor}")
    print(f"Promedio General   : {promedio:.2f}")
    print("\nCantidad de ocurrencias por cada calificación:")
    
    # Mostramos de forma descendente (de 20 a 0)
    for nota in range(20, -1, -1):
        print(f"Nota {nota:02d}: {frecuencias[nota]} estudiantes")

analizar_calificaciones()