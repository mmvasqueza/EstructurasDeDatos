import json
import os

base_dir = r"C:\Users\mvasqueza\Documents\antigravity\elegant-fermi\curso_estructuras_datos\notebooks"
os.makedirs(base_dir, exist_ok=True)

def create_nb(filename, cells):
    nb = {
      "nbformat": 4,
      "nbformat_minor": 5,
      "metadata": {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": "3.10.0"}
      },
      "cells": cells
    }
    with open(os.path.join(base_dir, filename), "w", encoding="utf-8") as f:
        json.dump(nb, f, indent=2, ensure_ascii=False)

def md(text):
    return {"cell_type": "markdown", "metadata": {}, "source": [line + "\n" for line in text.split("\n")]}

def code(text):
    return {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [line + "\n" for line in text.split("\n")]}

# U1
u1_cells = [
    md("# 1. Objetivos de Aprendizaje\n- Comprender sintaxis básica de Python\n- Aprender OOP\n\n# 2. Conceptos Teóricos\nBienvenido a Python. Una variable es como una caja."),
    md("## 3. Implementación en Python"),
    code("entero = 10\nflotante = 3.14\ntexto = 'Hola'\nbooleano = True\nprint(entero, flotante, texto, booleano)"),
    md("## 5. Práctica en Clase\nCrea una variable `edad` (int) y `nombre` (str)"),
    code("edad = 20\nnombre = 'Juan'\n\nassert isinstance(edad, int)\nassert isinstance(nombre, str)\nprint('Correcto!')"),
    md("## Operadores"),
    code("a = 10\nb = 3\nprint(a + b, a - b, a * b, a / b, a % b)"),
    md("## 4. Ejemplos Resueltos\nCalculadora"),
    code("def suma(a, b):\n    return a + b\n\nassert suma(2, 3) == 5\nprint('Correcto!')"),
    md("## Control de Flujo (if/for/while)"),
    code("for i in range(5):\n    if i % 2 == 0:\n        print(f'{i} es par')\n    else:\n        print(f'{i} es impar')"),
    md("## 6. Tarea\nFizzBuzz"),
    code("def fizzbuzz(n):\n    if n % 15 == 0: return 'FizzBuzz'\n    if n % 3 == 0: return 'Fizz'\n    if n % 5 == 0: return 'Buzz'\n    return n\n\nassert fizzbuzz(15) == 'FizzBuzz'\nassert fizzbuzz(3) == 'Fizz'\nprint('Correcto!')"),
    md("## 7. Mini-Proyecto\nClase Estudiante y Gestor de notas."),
    code("class Estudiante:\n    def __init__(self, nombre):\n        self.nombre = nombre\n\ne = Estudiante('Ana')\nassert e.nombre == 'Ana'\nprint('Fin Unidad 1')")
]
create_nb("nb_U1_python_fundamentos.ipynb", u1_cells)

# U2
u2_cells = [
    md("# 1. Objetivos de Aprendizaje\n- Entender Big O.\n# 2. Conceptos Teóricos"),
    md("## O(1) Constante"),
    code("def get_first(lista):\n    return lista[0]"),
    md("## 3. Implementación en Python: O(n) Lineal"),
    code("def find_element(lista, elem):\n    for x in lista:\n        if x == elem: return True\n    return False"),
    md("## 4. Ejemplos Resueltos: Medición de tiempos"),
    code("import time\n\nlista = list(range(10000))\nstart = time.time()\nfind_element(lista, -1)\nprint('Tiempo lineal:', time.time() - start)"),
    md("## 5. Práctica en Clase"),
    code("def es_par(n):\n    return n % 2 == 0\n\nassert es_par(4) == True\nprint('La complejidad de es_par es O(1)')"),
    md("## 6. Tarea\nAnalizar búsqueda binaria"),
    md("## 7. Mini-Proyecto\nComparar ordenamiento O(n^2) vs O(n log n)")
]
create_nb("nb_U2_bigO.ipynb", u2_cells)

# U3
u3_cells = [
    md("# 1. Objetivos de Aprendizaje\n# 2. Conceptos Teóricos\nListas Enlazadas"),
    md("## 3. Implementación en Python"),
    code("class Nodo:\n    def __init__(self, dato):\n        self.dato = dato\n        self.siguiente = None\n\nclass ListaEnlazada:\n    def __init__(self):\n        self.cabeza = None\n    \n    def insertar(self, dato):\n        nuevo = Nodo(dato)\n        nuevo.siguiente = self.cabeza\n        self.cabeza = nuevo\n    \n    def __str__(self):\n        actual = self.cabeza\n        res = []\n        while actual:\n            res.append(str(actual.dato))\n            actual = actual.siguiente\n        return ' -> '.join(res)"),
    md("## 4. Ejemplos Resueltos\nInsertar"),
    code("lista = ListaEnlazada()\nlista.insertar(3)\nlista.insertar(2)\nlista.insertar(1)\nassert str(lista) == '1 -> 2 -> 3'\nprint('Lista Enlazada correcta')"),
    md("## 5. Práctica en Clase\nBuscar elemento"),
    md("## 6. Tarea\nEliminar elemento"),
    md("## 7. Mini-Proyecto\nLista Doblemente Enlazada")
]
create_nb("nb_U3_listas_enlazadas.ipynb", u3_cells)

# U4
u4_cells = [
    md("# 1. Objetivos de Aprendizaje\n# 2. Conceptos Teóricos\nPilas (Stacks) LIFO"),
    md("## 3. Implementación en Python"),
    code("class Pila:\n    def __init__(self):\n        self.items = []\n    def push(self, item):\n        self.items.append(item)\n    def pop(self):\n        return self.items.pop()\n    def is_empty(self):\n        return len(self.items) == 0"),
    md("## 4. Ejemplos Resueltos: Paréntesis"),
    code("def check_parentesis(exp):\n    p = Pila()\n    for c in exp:\n        if c == '(': p.push(c)\n        elif c == ')':\n            if p.is_empty(): return False\n            p.pop()\n    return p.is_empty()\n\nassert check_parentesis('()()') == True\nassert check_parentesis('(()') == False\nprint('Pilas correctas')"),
    md("## 5. Práctica en Clase\nReverse String"),
    md("## 6. Tarea\nPost-fix eval"),
    md("## 7. Mini-Proyecto\nDecimal a binario con pila")
]
create_nb("nb_U4_pilas.ipynb", u4_cells)

# U5
u5_cells = [
    md("# 1. Objetivos de Aprendizaje\n# 2. Conceptos Teóricos\nColas (Queues) FIFO"),
    md("## 3. Implementación en Python"),
    code("class Cola:\n    def __init__(self):\n        self.items = []\n    def enqueue(self, item):\n        self.items.insert(0, item)\n    def dequeue(self):\n        return self.items.pop()\n    def is_empty(self):\n        return len(self.items) == 0"),
    md("## 4. Ejemplos Resueltos"),
    code("c = Cola()\nc.enqueue(1)\nc.enqueue(2)\nassert c.dequeue() == 1\nprint('Cola correcta')"),
    md("## 5. Práctica en Clase\nCola de Banco"),
    md("## 6. Tarea\nCola Circular"),
    md("## 7. Mini-Proyecto\nSimulador de caja de supermercado")
]
create_nb("nb_U5_colas.ipynb", u5_cells)

# U6
u6_cells = [
    md("# 1. Objetivos de Aprendizaje\n# 2. Conceptos Teóricos\nTablas Hash"),
    md("## 3. Implementación en Python"),
    code("class TablaHash:\n    def __init__(self):\n        self.size = 10\n        self.tabla = [[] for _ in range(self.size)]\n    \n    def hash_func(self, key):\n        return hash(key) % self.size\n    \n    def insertar(self, key, value):\n        idx = self.hash_func(key)\n        self.tabla[idx].append((key, value))\n    \n    def buscar(self, key):\n        idx = self.hash_func(key)\n        for k, v in self.tabla[idx]:\n            if k == key: return v\n        return None"),
    md("## 4. Ejemplos Resueltos"),
    code("th = TablaHash()\nth.insertar('A', 100)\nassert th.buscar('A') == 100\nprint('Hash correcto')"),
    md("## 5. Práctica en Clase\nContador de frecuencias"),
    md("## 6. Tarea\nComparar con dict"),
    md("## 7. Mini-Proyecto\nDiccionario de traducción custom")
]
create_nb("nb_U6_hash.ipynb", u6_cells)

# U7
u7_cells = [
    md("# 1. Objetivos de Aprendizaje\n# 2. Conceptos Teóricos\nRecursividad"),
    md("## 3. Implementación en Python\nFactorial"),
    code("def fact(n):\n    if n == 0: return 1\n    return n * fact(n-1)"),
    md("## 4. Ejemplos Resueltos\nFibonacci Memoization"),
    code("memo = {}\ndef fib(n):\n    if n in memo: return memo[n]\n    if n <= 1: return n\n    memo[n] = fib(n-1) + fib(n-2)\n    return memo[n]"),
    md("## 5. Práctica en Clase"),
    code("assert fact(5) == 120\nassert fib(10) == 55\nprint('Recursividad correcta')"),
    md("## 6. Tarea\nTorres de Hanoi"),
    md("## 7. Mini-Proyecto\nExplorador de laberintos")
]
create_nb("nb_U7_recursividad.ipynb", u7_cells)

# U8
u8_cells = [
    md("# 1. Objetivos de Aprendizaje\n# 2. Conceptos Teóricos\nOrdenamiento"),
    md("## 3. Implementación en Python\nBubble Sort"),
    code("def bubble_sort(arr):\n    n = len(arr)\n    for i in range(n):\n        for j in range(0, n-i-1):\n            if arr[j] > arr[j+1]:\n                arr[j], arr[j+1] = arr[j+1], arr[j]\n    return arr"),
    md("## 4. Ejemplos Resueltos"),
    code("assert bubble_sort([3,1,2]) == [1,2,3]\nprint('Ordenamiento correcto')"),
    md("## 5. Práctica en Clase\nMerge Sort"),
    md("## 6. Tarea\nQuick Sort"),
    md("## 7. Mini-Proyecto\nBenchmark de algoritmos")
]
create_nb("nb_U8_ordenamiento.ipynb", u8_cells)

# U9
u9_cells = [
    md("# 1. Objetivos de Aprendizaje\n# 2. Conceptos Teóricos\nÁrboles BST"),
    md("## 3. Implementación en Python"),
    code("class NodoArbol:\n    def __init__(self, valor):\n        self.valor = valor\n        self.izq = None\n        self.der = None"),
    md("## BST"),
    code("class BST:\n    def __init__(self):\n        self.raiz = None\n    def insertar(self, valor):\n        if not self.raiz: self.raiz = NodoArbol(valor)\n        else: self._insertar(self.raiz, valor)\n    def _insertar(self, nodo, valor):\n        if valor < nodo.valor:\n            if nodo.izq: self._insertar(nodo.izq, valor)\n            else: nodo.izq = NodoArbol(valor)\n        else:\n            if nodo.der: self._insertar(nodo.der, valor)\n            else: nodo.der = NodoArbol(valor)"),
    md("## 4. Ejemplos Resueltos"),
    code("arbol = BST()\narbol.insertar(10)\narbol.insertar(5)\nassert arbol.raiz.valor == 10\nassert arbol.raiz.izq.valor == 5\nprint('Arbol correcto')"),
    md("## 5. Práctica en Clase\nTravesías"),
    md("## 6. Tarea\nEliminar Nodo"),
    md("## 7. Mini-Proyecto\nIndice de buscador simple")
]
create_nb("nb_U9_arboles.ipynb", u9_cells)

# U10
u10_cells = [
    md("# 1. Objetivos de Aprendizaje\n# 2. Conceptos Teóricos\nGrafos"),
    md("## 3. Implementación en Python"),
    code("class Grafo:\n    def __init__(self):\n        self.adj = {}\n    def agregar_arista(self, u, v):\n        if u not in self.adj: self.adj[u] = []\n        if v not in self.adj: self.adj[v] = []\n        self.adj[u].append(v)\n        self.adj[v].append(u)"),
    md("## 4. Ejemplos Resueltos\nBFS"),
    code("def bfs(grafo, inicio):\n    visitados = set()\n    cola = [inicio]\n    recorrido = []\n    while cola:\n        nodo = cola.pop(0)\n        if nodo not in visitados:\n            visitados.add(nodo)\n            recorrido.append(nodo)\n            for vecino in grafo.adj.get(nodo, []):\n                if vecino not in visitados:\n                    cola.append(vecino)\n    return recorrido"),
    md("## 5. Práctica en Clase"),
    code("g = Grafo()\ng.agregar_arista(1, 2)\ng.agregar_arista(1, 3)\nassert bfs(g, 1) == [1, 2, 3]\nprint('Grafo correcto')"),
    md("## 6. Tarea\nDFS"),
    md("## 7. Mini-Proyecto\nDijkstra Mapa de Ciudades")
]
create_nb("nb_U10_grafos.ipynb", u10_cells)

print("All notebooks created successfully!")
