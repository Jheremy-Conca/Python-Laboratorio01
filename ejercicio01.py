def contar_coincidencias_fuerza_bruta(cadena, buscar):
    contador = 0
    n = len(cadena)
    m = len(buscar)
    
    # Recorremos la cadena posición por posición (Fuerza Bruta)
    for i in range(n - m + 1):
        # Extraemos el fragmento actual o "resultado parcial"
        fragmento = cadena[i:i+m]
        
        # Validamos si coincide con lo buscado
        if fragmento == buscar:
            contador += 1
    return contador

# --- Bloque Principal ---
print("--- EJERCICIO 1: CONTEO DE COINCIDENCIAS ---")
texto = input("Ingrese la cadena de texto: ")
valor_buscado = input("Ingrese el valor a buscar: ")
resultado = contar_coincidencias_fuerza_bruta(texto, valor_buscado)
print(f"El valor '{valor_buscado}' se encontró {resultado} veces en la cadena.")