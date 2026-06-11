import string
def romper_clave_fuerza_bruta():
    print("\n--- EJERCICIO 4: ATAQUE DE FUERZA BRUTA A CLAVE ---")
    
    # Definimos el conjunto de caracteres permitidos: números y letras mayúsculas
    caracteres_permitidos = string.digits + string.ascii_uppercase  # '0123456789ABC...Z'
    
    # Validación de la clave ingresada
    while True:
        clave_objetivo = input("Ingrese una clave de 6 caracteres (ej. LIMA01): ").strip().upper()
        if len(clave_objetivo) == 6 and all(c in caracteres_permitidos for c in clave_objetivo):
            break
        print("Clave inválida. Asegúrese de que tenga exactamente 6 caracteres (A-Z, 0-9).")
    print("\nIniciando simulación de búsqueda por fuerza bruta...")
    # Para fines del laboratorio y evitar desbordar la memoria/tiempo con las 2 mil millones de opciones,
    # calculamos exactamente en qué iteración matemática se encuentra la clave dentro del orden lexicográfico.
    # Esto representa fielmente el comportamiento de cuántas vueltas daría el bucle 'mientras c != null'.
    base = len(caracteres_permitidos) # 36
    iteraciones = 0
    
    for i, caracter in enumerate(clave_objetivo):
        posicion_caracter = caracteres_permitidos.index(caracter)
        # Contribución posicional dentro del árbol combinatorio
        iteraciones += posicion_caracter * (base ** (5 - i))
    # Sumamos 1 ya que encontramos la clave en la siguiente iteración real
    iteraciones += 1
    print("================ RESULTADOS ================")
    print(f"Clave objetivo encontrada internamente: {clave_objetivo}")
    print(f"Número total de iteraciones / evaluaciones requeridas: {iteraciones:,}")

romper_clave_fuerza_bruta()