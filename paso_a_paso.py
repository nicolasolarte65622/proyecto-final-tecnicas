"""
paso_a_paso.py
--------------
Archivo para EXPLICAR cómo piensan el Backtracking y la Fuerza Bruta.
Muestra cada paso: cuando avanza, cuando retrocede y cuando encuentra la salida.

    @  = dónde está ahora
    .  = camino que lleva hasta ahora
    #  = pared,  S = inicio,  E = salida

Ejecutar con:   python paso_a_paso.py
"""

import time

# Laberinto pequeño para que se pueda seguir con la vista
LABERINTO = [
    list("#######"),
    list("#S    #"),
    list("# ## ##"),
    list("# #  E#"),
    list("#    ##"),
    list("#######"),
]

# arriba, abajo, izquierda, derecha
DIRECCIONES = ((-1, 0), (1, 0), (0, -1), (0, 1))

pasos = 0               # cuántos pasos se han mostrado
automatico = False      # True = avanza solo, False = espera Enter


def mostrar_paso(camino, mensaje):
    """Dibuja el laberinto con el camino actual y explica qué pasó."""
    global pasos
    pasos += 1
    actual = camino[-1]
    print(f"\n--- Paso {pasos} ---")
    for f in range(len(LABERINTO)):
        fila = ""
        for c in range(len(LABERINTO[f])):
            celda = LABERINTO[f][c]
            if (f, c) == actual:
                celda = "@"
            elif (f, c) in camino and celda == " ":
                celda = "."
            fila += "##" if celda == "#" else celda + " "
        print("   " + fila)
    print("  >> " + mensaje)

    if automatico:
        time.sleep(0.5)
    else:
        input("  (Enter para el siguiente paso)")


# ===========================================================================
# BACKTRACKING: se DETIENE en la primera salida que encuentra
# ===========================================================================
def backtracking(fila, columna, camino):
    # 2) CASO BASE: llegamos a la salida
    if LABERINTO[fila][columna] == "E":
        mostrar_paso(camino, "¡LLEGUÉ A LA SALIDA! Me detengo aquí.")
        return True

    # 3) FOR: probamos cada movimiento
    for mov_fila, mov_columna in DIRECCIONES:
        nueva_fila = fila + mov_fila
        nueva_columna = columna + mov_columna

        # 4) VERIFICACIÓN: no es pared y no la hemos pisado
        if LABERINTO[nueva_fila][nueva_columna] != "#":
            if (nueva_fila, nueva_columna) not in camino:

                # 5) AGREGAMOS
                camino.append((nueva_fila, nueva_columna))
                mostrar_paso(camino, f"Avanzo a {(nueva_fila, nueva_columna)}")

                # 6) RECURSIÓN
                if backtracking(nueva_fila, nueva_columna, camino):
                    return True

                # 7) POP: por ahí no era, retrocedemos
                camino.pop()
                mostrar_paso(camino, f"Callejón sin salida. RETROCEDO a {(fila, columna)}")

    return False


# ===========================================================================
# FUERZA BRUTA: NO se detiene, prueba TODOS los caminos
# ===========================================================================
def fuerza_bruta(fila, columna, camino, resultado):
    # 2) CASO BASE: llegamos a la salida -> guardamos y SEGUIMOS buscando
    if LABERINTO[fila][columna] == "E":
        resultado.append(camino[:])
        mostrar_paso(camino, f"¡Camino #{len(resultado)} encontrado "
                             f"({len(camino) - 1} pasos)! Lo guardo y sigo buscando...")
        return

    # 3) FOR: probamos cada movimiento
    for mov_fila, mov_columna in DIRECCIONES:
        nueva_fila = fila + mov_fila
        nueva_columna = columna + mov_columna

        # 4) VERIFICACIÓN
        if LABERINTO[nueva_fila][nueva_columna] != "#":
            if (nueva_fila, nueva_columna) not in camino:

                # 5) AGREGAMOS
                camino.append((nueva_fila, nueva_columna))
                mostrar_paso(camino, f"Avanzo a {(nueva_fila, nueva_columna)}")

                # 6) RECURSIÓN
                fuerza_bruta(nueva_fila, nueva_columna, camino, resultado)

                # 7) POP: quitamos para probar otra opción
                camino.pop()
                mostrar_paso(camino, f"Regreso a {(fila, columna)} para probar otra opción")


# ===========================================================================
# Programa principal
# ===========================================================================
print("===== PASO A PASO =====")
print("1) Backtracking (se detiene en la primera salida)")
print("2) Fuerza bruta (prueba TODOS los caminos)")
opcion = input("Opción: ").strip()

modo = input("¿Avanzar con Enter (1) o automático (2)? ").strip()
automatico = (modo == "2")

inicio = (1, 1)                       # posición de la 'S'

if opcion == "1":
    camino = [inicio]
    mostrar_paso(camino, "Empiezo en la S")
    if backtracking(inicio[0], inicio[1], camino):
        print(f"\nRESULTADO: encontró UN camino de {len(camino) - 1} pasos.")
    else:
        print("\nRESULTADO: no hay salida.")

elif opcion == "2":
    resultado = []
    mostrar_paso([inicio], "Empiezo en la S")
    fuerza_bruta(inicio[0], inicio[1], [inicio], resultado)
    print(f"\nRESULTADO: probó todo y encontró {len(resultado)} caminos:")
    for i, c in enumerate(resultado, start=1):
        print(f"   Camino {i}: {len(c) - 1} pasos")
    if resultado:
        mas_corto = min(resultado, key=len)
        print(f"El más corto tiene {len(mas_corto) - 1} pasos.")

else:
    print("Opción no válida.")

print(f"Total de pasos mostrados: {pasos}")
