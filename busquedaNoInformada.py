from collections import deque
grafo = {
    "México gana fase de grupos": ["México vs Escocia", "México vs Nueva Zelanda"],
    "México vs Escocia": ["México vs Inglaterra (verde)", "México vs Croacia (rojo)"],
    "México vs Inglaterra (verde)": ["México vs Países Bajos"],
    "México vs Países Bajos": ["México vs Alemania"],
    "México vs Alemania": ["México vs Francia"],
    "México vs Francia": ["México Campeón"],
    "México Campeón": [],
    "México vs Nueva Zelanda": ["México vs Uruguay"],
    "México vs Uruguay": ["México vs Portugal"],
    "México vs Portugal": [],
    "México vs Croacia (rojo)": []
}


# ---------------- DFS ----------------
def dfs(grafo, inicio, meta):
    visitados = set()
    recorrido = []
    ruta = []

    def buscar(nodo):
        visitados.add(nodo)
        recorrido.append(nodo)
        ruta.append(nodo)

        if nodo == meta:
            return True

        for vecino in grafo[nodo]:
            if vecino not in visitados:
                if buscar(vecino):
                    return True

        # Backtracking
        ruta.pop()
        return False

    buscar(inicio)

    print("\n========== DFS ==========")
    print("Orden de exploración:")
    for nodo in recorrido:
        print(nodo)

    print("\nRuta encontrada:")
    print(" -> ".join(ruta))


# ---------------- BFS ----------------
def bfs(grafo, inicio, meta):
    visitados = set([inicio])
    cola = deque([inicio])

    padre = {inicio: None}
    recorrido = []

    while cola:
        actual = cola.popleft()
        recorrido.append(actual)

        if actual == meta:
            break

        for vecino in grafo[actual]:
            if vecino not in visitados:
                visitados.add(vecino)
                padre[vecino] = actual
                cola.append(vecino)

    # Reconstruir ruta
    ruta = []
    nodo = meta

    while nodo is not None:
        ruta.append(nodo)
        nodo = padre.get(nodo)

    ruta.reverse()

    print("\n========== BFS ==========")
    print("Orden de exploración:")
    for nodo in recorrido:
        print(nodo)

    print("\nRuta óptima:")
    print(" -> ".join(ruta))


# ---------------- PROGRAMA PRINCIPAL ----------------

inicio = "México gana fase de grupos"
meta = "México Campeón"

dfs(grafo, inicio, meta)
bfs(grafo, inicio, meta)