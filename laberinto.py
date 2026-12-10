"""
laberinto.py
------------
Proyecto Final de Técnicas de Programación: Solucionador de Laberintos.

Temas de la materia que se usan:
  1. LISTAS         -> el laberinto es una lista de listas (matriz)
  2. TUPLAS         -> posiciones (fila, columna) y direcciones
  3. DICCIONARIOS   -> laberintos guardados por nombre y estadísticas
  4. PILAS          -> clase Pila: deshacer movimientos y retroceso
  5. COLAS          -> clase Cola: BFS (camino más corto)
  6. RECURSIVIDAD   -> DFS recursivo y contar casillas libres
  7. BACKTRACKING   -> resolver el laberinto y generar laberintos
  8. FUERZA BRUTA   -> buscar TODOS los caminos y elegir el más corto

Símbolos:  "#" pared   " " camino   "S" inicio   "E" salida
Ejecutar con:   python laberinto.py
"""

import random
import time


# ===========================================================================
# 4) PILA y 5) COLA
# ===========================================================================
class Pila:
    """El último que entra es el primero que sale (LIFO)."""

    def __init__(self):
        self.elementos = []

    def push(self, dato):
        self.elementos.append(dato)

    def pop(self):
        return self.elementos.pop()

    def peek(self):
        return self.elementos[-1]

    def vacia(self):
        return len(self.elementos) == 0


class Cola:
    """El primero que entra es el primero que sale (FIFO)."""

    def __init__(self):
        self.elementos = []

    def encolar(self, dato):
        self.elementos.append(dato)

    def desencolar(self):
        return self.elementos.pop(0)

    def vacia(self):
        return len(self.elementos) == 0


# ===========================================================================
# 1) LISTAS, 2) TUPLAS y 3) DICCIONARIOS
# ===========================================================================
# 3) Diccionario: nombre del laberinto -> lista de textos (se convierte en matriz)
LABERINTOS = {
    "facil": [
        "#######",
        "#S  # #",
        "# # # #",
        "# #   #",
        "# ### #",
        "#    E#",
        "#######",
    ],
    "medio": [
        "#########",
        "#S    # #",
        "# ### # #",
        "#   #   #",
        "### # ###",
        "#     # #",
        "# ### # #",
        "#   #  E#",
        "#########",
    ],
    "dificil": [
        "#############",
        "#S  #     # #",
        "# # # ### # #",
        "# #   #   # #",
        "# ##### # # #",
        "#     # #   #",
        "### # # ### #",
        "#   #   #   #",
        "# ##### # # #",
        "#     #   #E#",
        "#############",
    ],
}

# 2) Tupla de tuplas: (cambio de fila, cambio de columna)
DIRECCIONES = ((-1, 0), (1, 0), (0, -1), (0, 1))   # arriba, abajo, izq, der

# 3) Diccionario: tecla -> dirección
TECLAS = {"w": (-1, 0), "s": (1, 0), "a": (0, -1), "d": (0, 1)}

# 3) Lista de diccionarios con las estadísticas de cada partida
estadisticas = []


def crear_matriz(lineas):
    """1) Convierte cada texto en una lista: queda una lista de listas."""
    return [list(linea) for linea in lineas]


def buscar(lab, simbolo):
    """Devuelve la posición (fila, columna) de un símbolo, como TUPLA."""
    for f in range(len(lab)):
        for c in range(len(lab[f])):
            if lab[f][c] == simbolo:
                return (f, c)


def es_libre(lab, pos):
    """True si la casilla está dentro del laberinto y no es pared."""
    f, c = pos
    return 0 <= f < len(lab) and 0 <= c < len(lab[0]) and lab[f][c] != "#"


def vecinos(lab, pos):
    """Lista de casillas libres a las que se puede mover desde 'pos'."""
    resultado = []
    for df, dc in DIRECCIONES:
        nueva = (pos[0] + df, pos[1] + dc)
        if es_libre(lab, nueva):
            resultado.append(nueva)
    return resultado


def mostrar(lab, camino=(), jugador=None):
    """Dibuja el laberinto. El camino se marca con '.' y el jugador con '@'."""
    for f in range(len(lab)):
        fila = ""
        for c in range(len(lab[f])):
            celda = lab[f][c]
            if (f, c) == jugador:
                celda = "@"
            elif (f, c) in camino and celda == " ":
                celda = "."
            fila += "##" if celda == "#" else celda + " "
        print("   " + fila)


# ===========================================================================
# 6) RECURSIVIDAD
# ===========================================================================
def contar_libres(lab, fila=0):
    """Cuenta las casillas que no son pared, fila por fila, de forma recursiva.
    Caso base: ya no hay más filas."""
    if fila == len(lab):
        return 0
    libres_en_fila = len(lab[fila]) - lab[fila].count("#")
    return libres_en_fila + contar_libres(lab, fila + 1)


def dfs_recursivo(lab, pos, visitados):
    """Recorre el laberinto en profundidad (DFS).
    Devuelve True si desde 'pos' se puede llegar a la salida."""
    if lab[pos[0]][pos[1]] == "E":          # caso base: llegamos
        return True
    visitados.add(pos)
    for siguiente in vecinos(lab, pos):
        if siguiente not in visitados:
            if dfs_recursivo(lab, siguiente, visitados):
                return True
    return False


# ===========================================================================
# 7) BACKTRACKING
# ===========================================================================
def resolver_backtracking(lab, camino, info):
    """Busca UN camino a la salida. Si se mete en un callejón, RETROCEDE.
    1) RESULTADO: 'camino' es una Pila con las casillas recorridas
       (se crea afuera, antes de llamar a la función, con la casilla 'S')."""
    fila, columna = camino.peek()          # casilla en la que estamos

    # 2) CASO BASE: si estamos en la salida, terminamos
    if lab[fila][columna] == "E":
        return True

    # 3) FOR: probamos cada uno de los movimientos posibles
    for mov_fila, mov_columna in DIRECCIONES:
        nueva_fila = fila + mov_fila
        nueva_columna = columna + mov_columna

        # 4) VERIFICACIÓN (3 condiciones):
        #    a) que la casilla esté dentro del laberinto
        #    b) que no sea pared
        #    c) que no la hayamos pisado ya en este camino
        if 0 <= nueva_fila < len(lab) and 0 <= nueva_columna < len(lab[0]):
            if lab[nueva_fila][nueva_columna] != "#":
                if (nueva_fila, nueva_columna) not in camino.elementos:

                    # 5) AGREGAMOS la casilla al camino
                    camino.push((nueva_fila, nueva_columna))

                    # 6) RECURSIÓN: seguimos desde la nueva casilla
                    if resolver_backtracking(lab, camino, info):
                        return True

                    # 7) POP: por ahí no era, RETROCEDEMOS
                    camino.pop()
                    info["retrocesos"] += 1

    return False


def generar_laberinto(filas, columnas):
    """Crea un laberinto aleatorio con backtracking (filas y columnas impares).
    Empieza todo con paredes y va 'cavando' pasillos de 2 en 2."""
    lab = [["#"] * columnas for _ in range(filas)]

    def cavar(f, c):
        lab[f][c] = " "
        direcciones = list(DIRECCIONES)
        random.shuffle(direcciones)
        for df, dc in direcciones:
            nf, nc = f + df * 2, c + dc * 2
            if 0 < nf < filas - 1 and 0 < nc < columnas - 1 and lab[nf][nc] == "#":
                lab[f + df][c + dc] = " "            # rompe la pared de en medio
                cavar(nf, nc)                         # sigue cavando (recursión)
        # si no hubo a dónde ir, la función termina = retrocede

    cavar(1, 1)
    lab[1][1] = "S"
    lab[filas - 2][columnas - 2] = "E"
    return lab


# ===========================================================================
# 5) BFS con COLA
# ===========================================================================
def bfs(lab):
    """Busca el camino MÁS CORTO revisando por niveles con una Cola."""
    inicio = buscar(lab, "S")
    cola = Cola()
    cola.encolar([inicio])                 # en la cola se guardan caminos
    visitados = {inicio}

    while not cola.vacia():
        camino = cola.desencolar()
        actual = camino[-1]
        if lab[actual[0]][actual[1]] == "E":
            return camino
        for siguiente in vecinos(lab, actual):
            if siguiente not in visitados:
                visitados.add(siguiente)
                cola.encolar(camino + [siguiente])
    return None


# ===========================================================================
# 8) FUERZA BRUTA
# ===========================================================================
def todos_los_caminos(lab, fila, columna, solucion, resultado):
    """Misma plantilla del backtracking, pero NO se detiene en la primera
    salida: prueba ABSOLUTAMENTE todos los caminos (fuerza bruta).
    1) RESULTADO: 'resultado' es una lista donde se guardan todos."""

    # 2) CASO BASE: llegamos a la salida -> guardamos una copia del camino
    if lab[fila][columna] == "E":
        resultado.append(solucion[:])
        return

    # 3) FOR: probamos cada uno de los movimientos posibles
    for mov_fila, mov_columna in DIRECCIONES:
        nueva_fila = fila + mov_fila
        nueva_columna = columna + mov_columna

        # 4) VERIFICACIÓN (3 condiciones)
        if 0 <= nueva_fila < len(lab) and 0 <= nueva_columna < len(lab[0]):
            if lab[nueva_fila][nueva_columna] != "#":
                if (nueva_fila, nueva_columna) not in solucion:

                    # 5) AGREGAMOS
                    solucion.append((nueva_fila, nueva_columna))

                    # 6) RECURSIÓN
                    todos_los_caminos(lab, nueva_fila, nueva_columna,
                                      solucion, resultado)

                    # 7) POP: quitamos para probar otro camino
                    solucion.pop()


# ===========================================================================
# Modo manual (usa la PILA para deshacer)
# ===========================================================================
def jugar(lab, nombre_lab):
    jugador = input("Tu nombre: ").strip() or "Anónimo"
    pos = buscar(lab, "S")
    historial = Pila()                       # posiciones anteriores
    pasos = 0
    inicio = time.time()

    while lab[pos[0]][pos[1]] != "E":
        print()
        mostrar(lab, jugador=pos)
        tecla = input("W/A/S/D mover, Z deshacer, Q salir: ").lower().strip()

        if tecla == "q":
            print("Partida abandonada.")
            return
        elif tecla == "z":
            if historial.vacia():
                print("No hay nada que deshacer.")
            else:
                pos = historial.pop()
                pasos -= 1
        elif tecla in TECLAS:
            df, dc = TECLAS[tecla]
            nueva = (pos[0] + df, pos[1] + dc)
            if es_libre(lab, nueva):
                historial.push(pos)
                pos = nueva
                pasos += 1
            else:
                print("¡Hay una pared!")
        else:
            print("Tecla no válida.")

    tiempo = round(time.time() - inicio, 1)
    print(f"\n¡Llegaste a la salida en {pasos} pasos y {tiempo} segundos!")
    # 3) Diccionario con los datos de la partida
    estadisticas.append({"jugador": jugador, "laberinto": nombre_lab,
                         "pasos": pasos, "tiempo": tiempo})


# ===========================================================================
# Menú principal
# ===========================================================================
def elegir_laberinto():
    nombres = list(LABERINTOS.keys())
    for i, nombre in enumerate(nombres, start=1):
        print(f"  {i}) {nombre}")
    opcion = input("Elige un laberinto: ").strip()
    if opcion.isdigit() and 1 <= int(opcion) <= len(nombres):
        nombre = nombres[int(opcion) - 1]
        return nombre, crear_matriz(LABERINTOS[nombre])
    print("Opción no válida, se usa 'facil'.")
    return "facil", crear_matriz(LABERINTOS["facil"])


def menu():
    while True:
        print("\n===== PROYECTO FINAL DE TÉCNICAS: LABERINTOS =====")
        print("1) Jugar en modo manual")
        print("2) Resolver con backtracking")
        print("3) Camino más corto con BFS")
        print("4) Fuerza bruta (todos los caminos) vs BFS")
        print("5) Generar laberinto aleatorio")
        print("6) Ver estadísticas")
        print("7) Salir")
        opcion = input("Opción: ").strip()

        if opcion == "1":
            nombre, lab = elegir_laberinto()
            jugar(lab, nombre)

        elif opcion == "2":
            nombre, lab = elegir_laberinto()
            print(f"\nCasillas libres (recursivo): {contar_libres(lab)}")
            inicio = buscar(lab, "S")
            if not dfs_recursivo(lab, inicio, set()):
                print("El laberinto no tiene salida.")
                continue
            camino = Pila()
            camino.push(inicio)                # empezamos en la 'S'
            info = {"retrocesos": 0}
            resolver_backtracking(lab, camino, info)
            mostrar(lab, camino.elementos)
            print(f"Pasos: {len(camino.elementos) - 1}   "
                  f"Retrocesos: {info['retrocesos']}")

        elif opcion == "3":
            nombre, lab = elegir_laberinto()
            camino = bfs(lab)
            if camino:
                mostrar(lab, camino)
                print(f"Camino más corto: {len(camino) - 1} pasos")
            else:
                print("No hay camino.")

        elif opcion == "4":
            nombre, lab = elegir_laberinto()
            caminos = []
            fila, columna = buscar(lab, "S")
            todos_los_caminos(lab, fila, columna, [(fila, columna)], caminos)
            if not caminos:
                print("No hay camino.")
                continue
            print(f"\nCaminos encontrados: {len(caminos)}")
            for i, c in enumerate(caminos, start=1):
                print(f"  Camino {i}: {len(c) - 1} pasos")
            mas_corto = min(caminos, key=len)
            print("\nEl más corto por fuerza bruta:")
            mostrar(lab, mas_corto)
            print(f"Fuerza bruta: {len(mas_corto) - 1} pasos")
            print(f"BFS:          {len(bfs(lab)) - 1} pasos")

        elif opcion == "5":
            lab = generar_laberinto(11, 15)
            nombre = f"aleatorio{len(LABERINTOS) - 2}"
            LABERINTOS[nombre] = ["".join(fila) for fila in lab]
            print(f"\nNuevo laberinto '{nombre}':")
            mostrar(lab)

        elif opcion == "6":
            if not estadisticas:
                print("Todavía no hay partidas.")
            for partida in estadisticas:
                print(f"  {partida['jugador']:12} {partida['laberinto']:12} "
                      f"{partida['pasos']:4} pasos  {partida['tiempo']} s")

        elif opcion == "7":
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    menu()
