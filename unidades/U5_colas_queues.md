# Unidad 5: Colas (Queues)

## 1. Objetivos de Aprendizaje
*   Comprender el concepto de Cola y el principio FIFO (First In, First Out).
*   Diferenciar entre distintos tipos de colas (Simple, Circular, Doble, Prioridad).
*   Implementar Colas en Python utilizando diferentes estructuras subyacentes.
*   Identificar escenarios del mundo real donde las colas son la estructura de datos ideal.
*   Aplicar colas para simulaciones y algoritmos de recorrido (como BFS).

## 2. Conceptos Teóricos

### ¿Qué es una Cola (Queue)?
Una cola es una colección ordenada de elementos donde las adiciones suceden en un extremo, llamado la **parte trasera** (rear), y las eliminaciones ocurren en el otro extremo, llamado el **frente** (front).

**Analogías del mundo real:**
*   La fila para pagar en el supermercado.
*   La cola de autos en un semáforo.
*   Una línea de ensamblaje.

### Principio FIFO (First In, First Out)
El primer elemento que entra a la cola es el primer elemento que sale. ¡Justicia absoluta!

**Diagrama ASCII de FIFO:**
```text
  OPERACIÓN ENQUEUE (Encolar)                OPERACIÓN DEQUEUE (Desencolar)

              Rear           Front                           Rear           Front
                   +---+---+---+                                  +---+---+
   'D' ----->      | C | B | A |             'A' Sale --->        | C | B | 
                   +---+---+---+                                  +---+---+
```

### Tipos de Colas
1.  **Cola Simple:** Inserción por un lado, extracción por el otro.
2.  **Cola Circular:** El último espacio se conecta con el primero para reutilizar memoria (muy útil en arrays de tamaño fijo).
3.  **Deque (Double Ended Queue):** Permite inserción y extracción por AMBOS extremos.
4.  **Cola de Prioridad:** Los elementos se desencolan basados en su "prioridad", no solo en su orden de llegada.

### Operaciones fundamentales
*   `enqueue(elemento)` / `encolar`: Añade un elemento a la parte trasera.
*   `dequeue()` / `desencolar`: Elimina y retorna el elemento del frente.
*   `front()` / `peek()`: Retorna el elemento del frente sin eliminarlo.
*   `is_empty()`: Retorna verdadero si la cola está vacía.
*   `size()`: Retorna la cantidad de elementos en la cola.

### Aplicaciones reales
*   **Buffer de impresión:** Los documentos se imprimen en el orden en que se enviaron.
*   **Programación de tareas:** Gestión de procesos en el sistema operativo.
*   **Algoritmos:** Búsqueda en Anchura (Breadth-First Search - BFS) en grafos/árboles.
*   **Simulaciones:** Modelado del tráfico, líneas de espera, atención al cliente.

---

## 3. Implementación en Python

### 3.1. Clase `Cola` con lista de Python
*Nota: Eliminar al inicio de una lista de Python (`pop(0)`) es $O(N)$ porque todos los elementos deben desplazarse. Más adelante veremos cómo optimizarlo.*

```python
class Cola:
    """Implementación de una Cola simple usando listas nativas de Python."""
    def __init__(self):
        self.items = []

    def is_empty(self) -> bool:
        return len(self.items) == 0

    def enqueue(self, item):
        """Añade un elemento al final (rear) de la cola."""
        self.items.append(item)

    def dequeue(self):
        """Elimina y retorna el elemento del frente (front) de la cola."""
        if not self.is_empty():
            return self.items.pop(0)
        raise IndexError("La cola está vacía")

    def front(self):
        if not self.is_empty():
            return self.items[0]
        raise IndexError("La cola está vacía")

    def size(self) -> int:
        return len(self.items)
```

### 3.2. Clase `ColaConNodos` usando Lista Enlazada
Esta implementación logra que tanto `enqueue` como `dequeue` sean de complejidad $O(1)$. Mantenemos un puntero al `frente` y otro al `final`.

```python
class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None

class ColaConNodos:
    def __init__(self):
        self.frente = None
        self.final = None
        self._size = 0

    def is_empty(self):
        return self.frente is None

    def enqueue(self, item):
        nuevo_nodo = Nodo(item)
        if self.is_empty():
            self.frente = nuevo_nodo
            self.final = nuevo_nodo
        else:
            self.final.siguiente = nuevo_nodo
            self.final = nuevo_nodo
        self._size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Cola vacía")
        
        dato_retorno = self.frente.dato
        self.frente = self.frente.siguiente
        
        if self.frente is None:
            self.final = None  # La cola quedó vacía
            
        self._size -= 1
        return dato_retorno
```

### 3.3. Clase `ColaCircular`
Utiliza un arreglo de tamaño fijo (simulado con una lista pre-dimensionada).

```python
class ColaCircular:
    def __init__(self, capacidad: int):
        self.capacidad = capacidad
        self.items = [None] * capacidad
        self.frente = 0
        self.final = 0
        self._size = 0

    def is_empty(self):
        return self._size == 0
        
    def is_full(self):
        return self._size == self.capacidad

    def enqueue(self, item):
        if self.is_full():
            raise OverflowError("La cola circular está llena")
            
        self.items[self.final] = item
        # Avanzamos el final circularmente
        self.final = (self.final + 1) % self.capacidad
        self._size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Cola vacía")
            
        dato = self.items[self.frente]
        self.items[self.frente] = None
        # Avanzamos el frente circularmente
        self.frente = (self.frente + 1) % self.capacidad
        self._size -= 1
        return dato
```

### 3.4. Clase `ColaDePrioridad` (básica)
Almacena elementos como tuplas `(prioridad, dato)`. En este ejemplo básico, usaremos una lista que se ordena, pero en la realidad suele implementarse con Montículos (Heaps).

```python
class ColaPrioridadBasica:
    def __init__(self):
        self.items = []

    def enqueue(self, prioridad: int, item):
        # Insertamos como tupla
        self.items.append((prioridad, item))
        # Ordenamos la lista por prioridad (mayor valor al final = mayor prioridad)
        # Ojo: esto es O(N log N)
        self.items.sort(key=lambda x: x[0])

    def dequeue(self):
        if len(self.items) == 0:
            raise IndexError("Cola vacía")
        # Pop al final de la lista extrae el de MAYOR prioridad (último)
        return self.items.pop()[1]
```

---

## 4. Ejemplos Resueltos

### Ejemplo 1: Simulador de fila de atención al cliente
Demuestra el principio FIFO.

```python
def atencion_al_cliente():
    fila = Cola()
    fila.enqueue("Ana")
    fila.enqueue("Beto")
    fila.enqueue("Carlos")
    
    print(f"Hay {fila.size()} clientes esperando.")
    
    while not fila.is_empty():
        cliente = fila.dequeue()
        print(f"Atendiendo a: {cliente}")
        
atencion_al_cliente()
# Salida esperada:
# Hay 3 clientes esperando.
# Atendiendo a: Ana
# Atendiendo a: Beto
# Atendiendo a: Carlos
```

### Ejemplo 2: Buffer de impresión
Simula recibir tareas de impresión y procesarlas en orden.

```python
class TareaImpresion:
    def __init__(self, paginas, documento):
        self.paginas = paginas
        self.documento = documento
        
def simulador_impresora(tareas: list):
    buffer = Cola()
    for t in tareas:
        buffer.enqueue(t)
        
    while not buffer.is_empty():
        tarea_actual = buffer.dequeue()
        print(f"Imprimiendo '{tarea_actual.documento}' ({tarea_actual.paginas} págs)...")

simulador_impresora([
    TareaImpresion(10, "Ensayo.pdf"), 
    TareaImpresion(2, "Foto.png"), 
    TareaImpresion(50, "Manual.docx")
])
```

### Ejemplo 3: Hot Potato (Papa Caliente)
Usamos una cola para simular el juego de los niños en un círculo pasándose una papa.

```python
def papa_caliente(nombres: list, num_pases: int) -> str:
    cola = Cola()
    for nombre in nombres:
        cola.enqueue(nombre)
        
    while cola.size() > 1:
        for _ in range(num_pases):
            # El de enfrente pasa atrás (simula el círculo)
            cola.enqueue(cola.dequeue())
            
        # El que tiene la papa (frente) es eliminado
        eliminado = cola.dequeue()
        print(f"¡{eliminado} eliminado!")
        
    return cola.dequeue() # El ganador

ganador = papa_caliente(["Bill", "David", "Susan", "Jane", "Kent", "Brad"], 7)
print(f"Ganador absoluto: {ganador}")
```

### Ejemplo 4: Cola de prioridad en hospital
Pacientes atendidos por nivel de gravedad (urgencia). Prioridad: 3 (Crítico), 2 (Grave), 1 (Estable).

```python
def triage_urgencias():
    urgencias = ColaPrioridadBasica()
    # enqueue(prioridad, paciente)
    urgencias.enqueue(1, "Paciente con dolor de cabeza")
    urgencias.enqueue(3, "Paciente con paro cardíaco")
    urgencias.enqueue(2, "Paciente con fractura de brazo")
    
    print("Orden de atención médica:")
    while len(urgencias.items) > 0:
        print(f"Atendiendo a: {urgencias.dequeue()}")

triage_urgencias()
# El paciente de prioridad 3 sale primero, luego el 2, luego el 1.
```

---

## 5. Práctica en Clase

### Ejercicio 1: Intercalar Colas
**Enunciado:** Escribe una función que reciba dos colas y devuelva una tercera cola intercalando sus elementos uno por uno.
```python
def intercalar(cola1: Cola, cola2: Cola) -> Cola:
    resultado = Cola()
    while not cola1.is_empty() or not cola2.is_empty():
        if not cola1.is_empty():
            resultado.enqueue(cola1.dequeue())
        if not cola2.is_empty():
            resultado.enqueue(cola2.dequeue())
    return resultado
```

### Ejercicio 2: Revertir Cola
**Enunciado:** Utiliza una **Pila** (de la Unidad 4) para invertir todos los elementos de una Cola.
```python
def revertir_cola(cola: Cola):
    # Asumiendo que la clase Pila está disponible
    pila = Pila()
    
    # Vaciamos la cola hacia la pila
    while not cola.is_empty():
        pila.push(cola.dequeue())
        
    # Vaciamos la pila de regreso a la cola
    while not pila.is_empty():
        cola.enqueue(pila.pop())
```

### Ejercicio 3: Palíndromos con Deque
**Enunciado:** Un Deque permite inserción/extracción en ambos extremos. Usando la clase `collections.deque` nativa de Python, verifica si una palabra es palíndroma comprobando ambos extremos a la vez.
```python
from collections import deque

def es_palindromo_deque(cadena: str) -> bool:
    d = deque(cadena.replace(" ", "").lower())
    
    while len(d) > 1:
        # Extraemos por la izquierda y derecha al mismo tiempo
        if d.popleft() != d.pop():
            return False
            
    return True
```

### Ejercicio 4: Uso de `queue.Queue`
**Enunciado:** Python tiene una librería nativa `queue` orientada a hilos. Escriba un script corto instanciando esta cola y usándola de forma síncrona.
```python
import queue

q = queue.Queue()
q.put("Manzana") # equivale a enqueue
q.put("Pera")
print(q.get()) # equivale a dequeue ("Manzana")
print(q.qsize()) # tamaño (1)
```

---

## 6. Tarea / Homework
*(Resuelve estos ejercicios en tu propio Jupyter Notebook).*

1.  **Deque Personalizado:** Implementa desde cero una clase `Deque` (Doble cola) que soporte `add_front`, `add_rear`, `remove_front`, `remove_rear`.
2.  **Ticketing System:** Diseña un sistema para asignar boletos de un concierto. Los usuarios VIP tienen prioridad sobre los normales. Usa colas.
3.  **Números Binarios:** Utiliza una cola para generar e imprimir los números binarios desde el $1$ hasta $N$. (Pista: Encola "1", luego desencola y encola el desencolado+"0" y desencolado+"1").
4.  **Invertir los primeros K:** Dada una cola de $N$ elementos y un entero $K$, escribe una función que invierta el orden de los primeros $K$ elementos de la cola, dejando los demás en el mismo orden.
5.  **Simulación de Cajas Registradoras:** Crea un modelo de un supermercado con una sola fila (cola) que atiende a $N$ cajas simultáneamente. Cuando una caja se desocupa, toma al primer cliente de la fila.

---

## 7. Mini-Proyecto: Simulador de Banco

### Enunciado
Desarrollar una simulación orientada a objetos de un banco. El objetivo es calcular el **tiempo de espera promedio** de los clientes.

Deberás implementar:
1.  Clase **Cajero**: Mantiene un estado (`ocupado` / `libre`) y maneja cuánto tiempo le toma atender al cliente actual.
2.  Clase **Cliente**: Guarda el minuto exacto (tiempo de simulación) en el que llegó al banco.
3.  Estructura **Cola**: Para manejar a los clientes en espera.
4.  Función principal **simulacion(tiempo_total, num_cajeros)**: Un bucle que avanza minuto a minuto.
    *   En cada minuto, puede o no llegar un cliente nuevo (probabilidad aleatoria).
    *   Si los cajeros están libres, toman clientes de la cola.
    *   El programa debe recopilar los tiempos de espera (minuto atendido - minuto llegada) para calcular el promedio final.

### Rúbrica (25 Puntos)
*   **5 pts**: Diseño correcto de las clases Cajero y Cliente.
*   **5 pts**: Uso correcto del TAD Cola (FIFO) para los clientes que aguardan.
*   **5 pts**: Lógica de simulación paso a paso (minuto a minuto) y manejo aleatorio de llegadas.
*   **5 pts**: Cálculo estadístico del tiempo de espera y presentación clara de resultados.
*   **5 pts**: Calidad del código, uso de principios de OOP y comentarios explicativos.

---

## 8. Recursos Adicionales
*   [Python collections.deque documentation](https://docs.python.org/3/library/collections.html#collections.deque)
*   [Simulaciones en Python - Real Python](https://realpython.com/)
*   Libro: *Data Structures and Algorithms in Python (Goodrich)* - Capítulo sobre Stacks, Queues y Deques.
