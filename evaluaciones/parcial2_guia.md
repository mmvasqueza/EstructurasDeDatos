# Guía del Parcial 2 (Semana 14)
## Programación con Estructuras de Datos en Python

### Información General
- **Duración:** 2 horas
- **Condiciones:** Sin libros. Se proveerá hoja de fórmulas de algoritmos.

### Temas Cubiertos y Ponderación
1. Recursividad (15%)
2. Algoritmos de Ordenamiento (Merge, Quick) (20%)
3. Árboles y BST (30%)
4. Grafos y Recorridos (35%)

---

### SECCIÓN A: Verdadero o Falso (10 preguntas - 5 pts)
1. QuickSort en el peor de los casos tiene una complejidad de O(n log n).
2. Todo Árbol Binario de Búsqueda (BST) está automáticamente balanceado.
3. BFS en un grafo encuentra el camino más corto si el grafo no es ponderado.
... (hasta 10)

### SECCIÓN B: Selección Múltiple (10 preguntas - 10 pts)
1. Para recorrer todos los nodos de un BST en orden ordenado, ¿qué recorrido se usa?
a) Pre-orden
b) In-orden
c) Post-orden
d) BFS

### SECCIÓN C: Análisis de Código (3 ejercicios - 10 pts)
**Ejercicio 1:**
Dado un grafo en matriz de adyacencia y un fragmento de código de DFS recursivo, indique el orden de nodos visitados.

**Criterios:** Trazabilidad de recursión (4 pts).

### SECCIÓN D: Implementación (1 problema - 15 pts)

**Problema:**
Dado un Árbol Binario de Búsqueda y un Grafo, implemente una función `encontrar_camino_en_grafo()` que use BFS para encontrar una ruta entre el nodo raíz del árbol y el nodo de valor máximo del árbol dentro del grafo.

**Criterios:**
- Obtener raíz y máximo del BST (5 pts)
- Implementación de BFS en el Grafo (10 pts)

---
### Respuestas
- A.1: F
- A.2: F
- A.3: V
- B.1: B
