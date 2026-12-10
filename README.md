# Proyecto Final de Técnicas

Solucionador de Laberintos — **Técnicas de Programación en Python**.

Programa de consola con menú para jugar laberintos a mano, resolverlos con
backtracking, BFS y fuerza bruta, y generar laberintos aleatorios.
Requiere Python 3 y no usa librerías externas (solo `random` y `time`).

## Archivos

```
Proyecto Final de Tecnicas/
├── laberinto.py      # El proyecto completo (menú)
├── paso_a_paso.py    # Demostración paso a paso del backtracking y la fuerza bruta
└── README.md
```

## Cómo ejecutarlo

```bash
python laberinto.py      # proyecto con menú
python paso_a_paso.py    # demostración paso a paso
```

En VS Code: abrir el archivo y presionar el botón ▶ (Run Python File).

---

## laberinto.py

### Menú

| Opción | Qué hace |
|---|---|
| 1) Jugar en modo manual | Mueves al jugador `@` con W/A/S/D, deshaces con Z y sales con Q. Al llegar a la salida se guardan tus estadísticas. |
| 2) Resolver con backtracking | Cuenta las casillas libres, revisa con DFS que haya salida y muestra el camino encontrado, sus pasos y cuántas veces retrocedió. |
| 3) Camino más corto con BFS | Muestra el camino más corto usando una Cola. |
| 4) Fuerza bruta vs BFS | Encuentra todos los caminos, elige el más corto y lo compara con BFS. |
| 5) Generar laberinto aleatorio | Crea un laberinto de 11x15 con backtracking y lo agrega a la lista (`aleatorio1`, `aleatorio2`, ...). |
| 6) Ver estadísticas | Muestra jugador, laberinto, pasos y tiempo de cada partida. |
| 7) Salir | Termina el programa. |

Laberintos incluidos: `facil`, `medio` y `dificil`.

Símbolos: `#` pared, ` ` camino, `S` inicio, `E` salida, `.` camino encontrado, `@` jugador.

### Cómo está organizado el código

**Estructuras**
- `Pila`: `push`, `pop`, `peek`, `vacia`. El último que entra es el primero que sale.
- `Cola`: `encolar`, `desencolar`, `vacia`. El primero que entra es el primero que sale.

**Datos**
- `LABERINTOS`: diccionario con los laberintos por nombre (`facil`, `medio`, `dificil`).
- `DIRECCIONES`: tupla con los 4 movimientos `(cambio_fila, cambio_columna)`.
- `TECLAS`: diccionario que convierte W/A/S/D en una dirección.
- `estadisticas`: lista donde cada partida es un diccionario `{jugador, laberinto, pasos, tiempo}`.

**Funciones de apoyo**
- `crear_matriz`: convierte el laberinto de textos a lista de listas.
- `buscar`: devuelve la posición `(fila, columna)` de `S` o `E`.
- `es_libre`: dice si una casilla está dentro del laberinto y no es pared.
- `vecinos`: lista de casillas libres alrededor de una posición.
- `mostrar`: dibuja el laberinto con el camino (`.`) o el jugador (`@`).

**Algoritmos**
- `contar_libres` (recursivo): cuenta las casillas libres de una fila y se llama a sí mismo con la siguiente. Caso base: no hay más filas.
- `dfs_recursivo` (recursivo): recorre en profundidad y dice si se puede llegar a la salida.
- `resolver_backtracking`: busca **un** camino y se detiene al encontrarlo. Usa una `Pila` como camino.
- `bfs`: busca el camino **más corto** revisando por niveles con una `Cola`.
- `todos_los_caminos` (fuerza bruta): prueba **todos** los caminos posibles y los guarda.
- `generar_laberinto`: empieza todo con paredes y "cava" pasillos al azar con backtracking.
- `jugar`: modo manual. Guarda cada posición en una `Pila` para poder deshacer con Z.

### Plantilla del backtracking

`resolver_backtracking` y `todos_los_caminos` siguen la misma plantilla, con los pasos numerados en los comentarios:

1. **Resultado**: dónde se guarda la solución.
2. **Caso base**: si llegamos a la `E`, guardar o terminar.
3. **For**: probar cada uno de los 4 movimientos.
4. **Verificación**: dentro del laberinto, no es pared, no la pisamos ya.
5. **Agregar** la casilla al camino.
6. **Recursión**: seguir desde la nueva casilla.
7. **Pop**: quitar la casilla = **retroceder**.

La diferencia: el backtracking se **detiene** en la primera salida; la fuerza bruta
**sigue** hasta probar todos los caminos.

En el laberinto `dificil` se nota: el backtracking encuentra un camino de 26 pasos,
mientras que BFS y la fuerza bruta encuentran el más corto, de 22 pasos.

---

## paso_a_paso.py

Sirve para **explicar** cómo piensan el backtracking y la fuerza bruta. Usa un laberinto
pequeño propio y, en cada paso, dibuja el laberinto (`@` = dónde está, `.` = camino que lleva)
y dice qué hizo:

```
  >> Avanzo a (4, 1)
  >> Callejón sin salida. RETROCEDO a (3, 1)
  >> ¡Camino #1 encontrado (8 pasos)! Lo guardo y sigo buscando...
```

Al iniciar pregunta:
- **1) Backtracking** o **2) Fuerza bruta**.
- Avanzar con **Enter** (paso por paso) o en modo **automático**.

Resultado en ese laberinto:
- **Backtracking**: se queda con el primer camino que encuentra (8 pasos, 22 pasos mostrados).
- **Fuerza bruta**: prueba todo, encuentra 3 caminos y elige el más corto (6 pasos, 92 pasos mostrados).

## Temas de la materia

| # | Tema | Dónde está |
|---|---|---|
| 1 | Listas | El laberinto es una lista de listas (`crear_matriz`). |
| 2 | Tuplas | Posiciones `(fila, columna)` y `DIRECCIONES`. |
| 3 | Diccionarios | `LABERINTOS`, `TECLAS` y las estadísticas de cada partida. |
| 4 | Pilas | `Pila`: deshacer en modo manual y camino del backtracking. |
| 5 | Colas | `Cola`: usada en `bfs`. |
| 6 | Recursividad | `contar_libres` y `dfs_recursivo`. |
| 7 | Backtracking | `resolver_backtracking` y `generar_laberinto`. |
| 8 | Fuerza bruta | `todos_los_caminos`, comparado con BFS. |
