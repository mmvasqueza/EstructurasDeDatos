# Unidad 3: Listas Enlazadas

## 1. Objetivos de Aprendizaje
- Comprender la arquitectura de la memoria y por qué los arreglos tradicionales tienen limitaciones.
- Entender el concepto abstracto de Nodos y Enlaces.
- Implementar Listas Simplemente Enlazadas y Doblemente Enlazadas usando Programación Orientada a Objetos.
- Analizar la complejidad de tiempo de las operaciones de una lista enlazada vs una lista dinámica de Python (Arrays).

## 2. Conceptos Teóricos

### Limitaciones de las listas de Python (Arrays / Listas dinámicas)
Las listas nativas en Python se comportan por debajo como "Dynamic Arrays". 
- Se almacenan en **bloques contiguos** de memoria.
- Insertar un elemento al inicio cuesta **O(n)** porque hay que mover todos los demás elementos hacia la derecha para hacerle espacio.
- La memoria a veces se desperdicia, ya que deben reservar más espacio del que usan inmediatamente (capacity allocation).

### Concepto de Nodo y Enlace
En una **Lista Enlazada**, los elementos *no* están juntos en la memoria física. Se conectan mediante "punteros" o "referencias".
- **Nodo (Node):** Es una caja que almacena dos cosas: 
  1) El valor (dato) 
  2) La referencia (enlace/pointer) al *siguiente* nodo.
- El primer nodo se llama **Cabeza (Head)**. El último apunta a **Null/None**.

*Analogía:* Una búsqueda del tesoro donde la pista A te lleva a la ubicación B, la B a la C, y así sucesivamente.

### Tipos de Listas Enlazadas

1. **Simplemente Enlazada:** Solo puedes avanzar hacia adelante. (Head -> Nodo1 -> Nodo2 -> None).
2. **Doblemente Enlazada:** Cada nodo tiene apuntador al siguiente Y al anterior. Permite avanzar en ambas direcciones.
3. **Circular:** El último nodo apunta de vuelta al Head en lugar de apuntar a None.

### Diagramas ASCII detallados de estructura

**Lista Simplemente Enlazada:**
```text
  HEAD
   |
[Dato|Sig] ---> [Dato|Sig] ---> [Dato|Sig] ---> None
```

**Lista Doblemente Enlazada:**
```text
       HEAD
        |
None <- [Ant|Dato|Sig] <==> [Ant|Dato|Sig] <==> [Ant|Dato|Sig] -> None
```

### Complejidad de Operaciones (Vs Arrays)
| Operación | Array (Python List) | Lista Simplemente Enlazada |
| :--- | :--- | :--- |
| Acceso por índice | **O(1)** | O(n) |
| Insertar/Eliminar al inicio | O(n) | **O(1)** |
| Insertar/Eliminar al final | O(1)* amortizado | O(n) o O(1) (si hay pointer Tail) |
| Búsqueda de valor | O(n) | O(n) |

## 3. Implementación OOP Python

```python
class Nodo:
    """Clase que representa un nodo individual en una lista enlazada."""
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None  # Puntero al siguiente nodo

class ListaEnlazada:
    """Clase que maneja una Lista Simplemente Enlazada."""
    def __init__(self):
        self.cabeza = None

    def esta_vacia(self):
        return self.cabeza is None

    def insertar_inicio(self, dato):
        """O(1) - Inserta en la cabeza"""
        nuevo_nodo = Nodo(dato)
        nuevo_nodo.siguiente = self.cabeza
        self.cabeza = nuevo_nodo

    def insertar_final(self, dato):
        """O(n) - Recorre hasta el final para insertar"""
        nuevo_nodo = Nodo(dato)
        if self.esta_vacia():
            self.cabeza = nuevo_nodo
            return
            
        actual = self.cabeza
        while actual.siguiente is not None:
            actual = actual.siguiente
        actual.siguiente = nuevo_nodo

    def buscar(self, valor):
        """O(n) - Retorna True si el valor existe"""
        actual = self.cabeza
        while actual is not None:
            if actual.dato == valor:
                return True
            actual = actual.siguiente
        return False

    def eliminar(self, valor):
        """O(n) - Busca y elimina la primera aparición de valor"""
        if self.esta_vacia():
            return

        if self.cabeza.dato == valor:
            self.cabeza = self.cabeza.siguiente
            return

        actual = self.cabeza
        # Mirar un paso adelante para puentear el nodo a eliminar
        while actual.siguiente is not None:
            if actual.siguiente.dato == valor:
                actual.siguiente = actual.siguiente.siguiente
                return
            actual = actual.siguiente

    def mostrar(self):
        """Devuelve representación en string O(n)"""
        elementos = []
        actual = self.cabeza
        while actual:
            elementos.append(str(actual.dato))
            actual = actual.siguiente
        elementos.append("None")
        return " -> ".join(elementos)

    def longitud(self):
        """Cuenta la cantidad de nodos O(n)"""
        contador = 0
        actual = self.cabeza
        while actual:
            contador += 1
            actual = actual.siguiente
        return contador
```

## 4. Ejemplos Resueltos

### Ejemplo 1: Creación y uso básico
```python
# Instanciar y cargar datos
mi_lista = ListaEnlazada()
mi_lista.insertar_inicio(10)
mi_lista.insertar_inicio(20)
mi_lista.insertar_final(30)

# Debería mostrar: 20 -> 10 -> 30 -> None
print(mi_lista.mostrar())
assert mi_lista.longitud() == 3
```

### Ejemplo 2: Eliminación de un elemento
```python
lista_letras = ListaEnlazada()
for letra in ['A', 'B', 'C', 'D']:
    lista_letras.insertar_final(letra)

# Estado: A -> B -> C -> D -> None
lista_letras.eliminar('C')
# Nuevo estado: A -> B -> D -> None

assert lista_letras.buscar('C') == False
```

### Ejemplo 3: Implementando un Nodo Doble
```python
class NodoDoble:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None
        self.anterior = None # Nueva referencia!

class ListaDoblementeEnlazadaBasica:
    def __init__(self):
        self.cabeza = None

    def insertar_inicio(self, dato):
        nuevo = NodoDoble(dato)
        if self.cabeza is None:
            self.cabeza = nuevo
        else:
            nuevo.siguiente = self.cabeza
            self.cabeza.anterior = nuevo
            self.cabeza = nuevo
```

## 5. Práctica en Clase

### Ejercicio Guiado 1
**Problema:** Queremos saber el valor del nodo que está en el índice `i`. Si `i` es mayor a la longitud, lanza excepción.
**Solución:**
```python
def obtener_en_indice(lista, indice):
    actual = lista.cabeza
    contador = 0
    while actual:
        if contador == indice:
            return actual.dato
        contador += 1
        actual = actual.siguiente
    raise IndexError("Índice fuera de rango")
```

### Ejercicio Guiado 2
**Problema:** Implementa un método que limpie (vacíe) toda la lista en O(1).
**Solución:**
```python
# Como método dentro de la clase ListaEnlazada
def vaciar(self):
    self.cabeza = None # El Garbage Collector de Python limpia los nodos huérfanos
```

### Ejercicio Guiado 3
**Problema:** ¿Cómo optimizar `insertar_final(dato)` para que sea O(1) en vez de O(n)?
**Solución:**
Debemos agregar un atributo `self.cola` (tail) a la clase `ListaEnlazada` que siempre apunte al último nodo. Así, al insertar al final, solo hacemos `self.cola.siguiente = nuevo_nodo` y actualizamos `self.cola`.

### Ejercicio Guiado 4
**Problema:** Invierte los enlaces de una lista simplemente enlazada.
**Solución:**
```python
def invertir_lista(lista):
    anterior = None
    actual = lista.cabeza
    while actual:
        siguiente = actual.siguiente # Guardar temporalmente
        actual.siguiente = anterior  # Voltear puntero
        anterior = actual            # Avanzar pointers
        actual = siguiente
    lista.cabeza = anterior
```

## 6. Tarea / Homework
1. Extiende la clase `ListaEnlazada` para incluir un método `eliminar_en_indice(self, indice)` que elimine el nodo en esa posición.
2. Escribe una función independiente que reciba dos Listas Enlazadas ordenadas y devuelva una nueva Lista Enlazada combinada (merge).
3. ¿Cómo detectarías si una Lista Enlazada tiene un ciclo (circuito cerrado infinito) en ella? (Bono: Investiga el algoritmo de liebre y tortuga).
4. Implementa el método `insertar_en(self, dato, indice)` para la lista simplemente enlazada.
5. Explica un caso real (software moderno) donde usarías una Lista Doblemente Enlazada.

## 7. Mini-Proyecto: 'Lista de Reproducción Musical'
**Enunciado:** 
Vas a modelar el comportamiento de un reproductor de música local (como Spotify/Winamp). Debes crear una **Lista Doblemente Enlazada** donde cada Nodo es una `Cancion` (título, artista, duración).

**Requisitos:**
- Las clases `NodoCancion` y `Playlist` (ListaDoble).
- Métodos requeridos: 
  - `agregar_cancion(titulo)` (al final)
  - `reproducir_siguiente()` (avanza el puntero de canción actual)
  - `reproducir_anterior()` (retrocede, si está en la primera no hace nada)
  - `eliminar_cancion(titulo)`
- Tu programa debe mantener un puntero especial a la `cancion_actual`.

**Rúbrica:**
- Estructura correcta de Lista Doblemente Enlazada (30%)
- Manejo correcto del puntero `cancion_actual` al avanzar y retroceder (30%)
- Operaciones de agregar/eliminar sin romper los enlaces (20%)
- Calidad de código, uso de OOP, y docstrings en español (20%)

## 8. Recursos Adicionales
- VisualGo Linked Lists: https://visualgo.net/en/list
- Documentación de collections.deque en Python (que implementa listas doblemente enlazadas subyacentemente).
