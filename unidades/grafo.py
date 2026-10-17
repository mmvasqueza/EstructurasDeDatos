from collections import deque
import heapq
import numpy as np
import networkx as nx
import matplotlib.pyplot as plt

# --- 1. Definición de tus clases de Grafo ---

class Grafo:
    def __init__(self, dirigido=False):
        """Inicializa un grafo con una lista de adyacencia (diccionario)."""
        self.adj = {}
        self.dirigido = dirigido

    def agregar_vertice(self, v):
        """Agrega un vértice al grafo."""
        if v not in self.adj:
            self.adj[v] = []

    def agregar_arista(self, u, v):
        """Agrega una arista entre u y v."""
        self.agregar_vertice(u)
        self.agregar_vertice(v)
        
        self.adj[u].append(v)
        if not self.dirigido:
            self.adj[v].append(u)

    def vecinos(self, v):
        """Retorna los vecinos de un vértice."""
        return self.adj.get(v, [])

    def bfs(self, inicio):
        """Recorrido en Anchura."""
        visitados = set()
        cola = deque([inicio])
        resultado = []

        visitados.add(inicio)

        while cola:
            actual = cola.popleft()
            resultado.append(actual)

            for vecino in self.vecinos(actual):
                if vecino not in visitados:
                    visitados.add(vecino)
                    cola.append(vecino)
                    
        return resultado

    def dfs(self, inicio, visitados=None, resultado=None):
        """Recorrido en Profundidad (Recursivo)."""
        if visitados is None:
            visitados = set()
            resultado = []

        visitados.add(inicio)
        resultado.append(inicio)

        for vecino in self.vecinos(inicio):
            if vecino not in visitados:
                self.dfs(vecino, visitados, resultado)
                
        return resultado

    def mostrar(self):
        """Muestra el grafo."""
        for v, vecinos in self.adj.items():
            print(f"{v} -> {vecinos}")


class GrafoPonderado(Grafo):
    def __init__(self, dirigido=False):
        super().__init__(dirigido)

    def agregar_arista(self, u, v, peso):
        self.agregar_vertice(u)
        self.agregar_vertice(v)
        
        self.adj[u].append((v, peso))
        if not self.dirigido:
            self.adj[v].append((u, peso))
            
    def vecinos(self, v):
        """Retorna los vecinos de un vértice sin el peso para compatibilidad."""
        return [vecino for vecino, peso in self.adj.get(v, [])]
        
    def dijkstra(self, inicio):
        """Calcula el camino más corto desde 'inicio' a todos los demás vértices."""
        distancias = {v: float('infinity') for v in self.adj}
        distancias[inicio] = 0
        pq = [(0, inicio)]
        
        while pq:
            dist_actual, actual = heapq.heappop(pq)
            
            if dist_actual > distancias[actual]:
                continue
                
            for vecino, peso in self.adj.get(actual, []):
                distancia = dist_actual + peso
                
                if distancia < distancias[vecino]:
                    distancias[vecino] = distancia
                    heapq.heappush(pq, (distancia, vecino))
                    
        return distancias


# --- 2. Definición de datos (Ciudades y Conexiones) ---
ciudades = [
    "Managua", "Masaya", "Granada",
    "Leon", "Tipitapa"
]

carreteras = [
    ("Managua", "Masaya"),
    ("Managua", "Leon"),
    ("Managua", "Tipitapa"),
    ("Masaya", "Granada"),
    ("Granada", "Leon"),
    ("Tipitapa", "Masaya")
]

autobuses = [
    ("Managua", "Masaya"),
    ("Managua", "Granada"),
    ("Masaya", "Granada"),
    ("Leon", "Granada")
]


# --- 3. Construcción y uso de las estructuras de objetos ---

print("=== RED DE CARRETERAS (Grafo) ===")
grafo_carreteras = Grafo(dirigido=False)
for ciudad in ciudades:
    grafo_carreteras.agregar_vertice(ciudad)
for u, v in carreteras:
    grafo_carreteras.agregar_arista(u, v)
grafo_carreteras.mostrar()

print("\nRecorrido BFS (Carreteras) desde Managua:")
print(grafo_carreteras.bfs("Managua"))


print("\n=== RED DE AUTOBUSES (Grafo) ===")
grafo_autobuses = Grafo(dirigido=False)
for ciudad in ciudades:
    grafo_autobuses.agregar_vertice(ciudad)
for u, v in autobuses:
    grafo_autobuses.agregar_arista(u, v)
grafo_autobuses.mostrar()

print("\nRecorrido DFS (Autobuses) desde Managua:")
print(grafo_autobuses.dfs("Managua"))


# --- 4. Visualización gráfica con NetworkX y Matplotlib ---
G = nx.Graph()
G.add_nodes_from(ciudades)
G.add_edges_from(carreteras)
G.add_edges_from(autobuses)

pos = nx.spring_layout(G, seed=7)

plt.figure(figsize=(11, 7))

nx.draw_networkx_nodes(
    G, pos, node_size=2200,
    node_color="lightblue",
    edgecolors="navy"
)

nx.draw_networkx_labels(
    G, pos, font_size=10
)

# Dibujar carreteras
nx.draw_networkx_edges(
    G, pos, edgelist=carreteras,
    edge_color="blue", width=2.5
)

# Dibujar autobuses con líneas discontinuas
nx.draw_networkx_edges(
    G, pos, edgelist=autobuses,
    edge_color="darkorange",
    style="dashed", width=2
)

plt.title("Grafo de ciudades adaptado a la estructura de clases")
plt.figtext(
    0.5, 0.02,
    "Azul = carretera | Naranja discontinuo = autobús",
    ha="center"
)
plt.axis("off")
plt.tight_layout()
plt.show()