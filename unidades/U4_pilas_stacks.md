# Unidad 4: Pilas (Stacks)

## 1. Objetivos de Aprendizaje
*   Comprender el concepto de Tipo Abstracto de Datos (TAD) y su aplicación.
*   Entender y aplicar el principio LIFO (Last In, First Out) de las pilas.
*   Implementar el TAD Pila utilizando listas de Python y listas enlazadas.
*   Resolver problemas computacionales utilizando pilas, como la evaluación de expresiones y el balanceo de símbolos.
*   Diseñar y construir aplicaciones que dependan de estados históricos (deshacer/rehacer).

## 2. Conceptos Teóricos

### Concepto de TAD (Tipo Abstracto de Datos)
Un Tipo Abstracto de Datos es un modelo matemático para tipos de datos donde definimos el comportamiento (qué operaciones se pueden hacer) desde el punto de vista de quien lo usa, ocultando la implementación interna. ¡Es como conducir un auto! Sabes cómo usar el volante y los pedales, pero no necesitas conocer el funcionamiento interno del motor.

### ¿Qué es una Pila (Stack)?
Una pila es una colección ordenada de elementos donde la inserción y la eliminación de datos ocurren siempre en el mismo extremo, llamado **tope** (top). 

**Analogías del mundo real:**
*   Una pila de platos limpios en la cafetería.
*   Una pila de libros en tu escritorio.
*   Un tubo de pelotas de tenis.

### Principio LIFO (Last In, First Out)
El último elemento en entrar a la pila es el primer elemento en salir de ella.

**Diagrama ASCII de LIFO:**
```text
  OPERACIÓN PUSH (Insertar)          OPERACIÓN POP (Eliminar)

        | 'C' | <--- Último en entrar       |     |  --- 'C' Sale primero!
        | 'B' |                             | 'B' | <--- Nuevo tope
        | 'A' |                             | 'A' |
        +-----+                             +-----+
```

### Operaciones fundamentales
*   `push(elemento)`: Añade un nuevo elemento al tope de la pila.
*   `pop()`: Elimina y devuelve el elemento que está en el tope.
*   `peek()` o `top()`: Devuelve el elemento del tope sin eliminarlo.
*   `is_empty()`: Devuelve verdadero si la pila está vacía.
*   `size()`: Devuelve el número de elementos en la pila.

### Aplicaciones reales
*   **Pila de llamadas (Call Stack):** El sistema operativo gestiona las llamadas a funciones en programación.
*   **Historial del navegador:** El botón de "Atrás" utiliza una pila de las URLs visitadas.
*   **Deshacer/Rehacer (Undo/Redo):** Editores de texto y software de diseño.
*   **Compiladores:** Análisis sintáctico, evaluación de expresiones matemáticas y balanceo de paréntesis.

---

## 3. Implementación en Python

### 3.1. Clase `Pila` con lista interna de Python
Aprovecharemos las capacidades de las listas integradas (`list`) de Python. Insertar y eliminar al final de una lista es eficiente $O(1)$.

```python
class Pila:
    """
    Implementación de una Pila (Stack) utilizando una lista nativa de Python.
    """
    def __init__(self):
        # Inicializamos una lista vacía para almacenar los elementos
        self.items = []

    def is_empty(self) -> bool:
        """Retorna True si la pila está vacía, False en caso contrario."""
        return len(self.items) == 0

    def push(self, item):
        """Añade un elemento al tope de la pila."""
        self.items.append(item)

    def pop(self):
        """Elimina y retorna el elemento en el tope de la pila.
        Lanza IndexError si la pila está vacía."""
        if not self.is_empty():
            return self.items.pop()
        raise IndexError("La pila está vacía")

    def peek(self):
        """Retorna el elemento en el tope sin eliminarlo.
        Lanza IndexError si la pila está vacía."""
        if not self.is_empty():
            return self.items[-1]
        raise IndexError("La pila está vacía")

    def size(self) -> int:
        """Retorna el número de elementos en la pila."""
        return len(self.items)
        
    def __str__(self) -> str:
        """Representación en string de la pila."""
        return str(self.items)
```

### 3.2. Clase `PilaConNodos` usando Lista Enlazada
Conectando con la unidad anterior, podemos crear una pila utilizando nodos. El tope de la pila será la "cabeza" de nuestra lista enlazada.

```python
class Nodo:
    """Clase para representar un nodo en la estructura enlazada."""
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None

class PilaConNodos:
    """
    Implementación de una Pila (Stack) utilizando una lista enlazada simple.
    """
    def __init__(self):
        self.tope = None
        self._size = 0

    def is_empty(self) -> bool:
        return self.tope is None

    def push(self, item):
        # Creamos el nuevo nodo
        nuevo_nodo = Nodo(item)
        # El siguiente del nuevo nodo es el tope actual
        nuevo_nodo.siguiente = self.tope
        # El nuevo tope es el nuevo nodo
        self.tope = nuevo_nodo
        self._size += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("La pila está vacía")
        # Guardamos el dato a retornar
        dato_retorno = self.tope.dato
        # El nuevo tope es el siguiente del tope actual
        self.tope = self.tope.siguiente
        self._size -= 1
        return dato_retorno

    def peek(self):
        if self.is_empty():
            raise IndexError("La pila está vacía")
        return self.tope.dato

    def size(self) -> int:
        return self._size
```

---

## 4. Ejemplos Resueltos

### Ejemplo 1: Verificador de paréntesis balanceados
Un uso clásico de las pilas es verificar si una expresión tiene sus símbolos de agrupación correctamente balanceados.

```python
def parentesis_balanceados(expresion: str) -> bool:
    """Verifica si los paréntesis, corchetes y llaves están balanceados."""
    pila = Pila()
    pares = {')': '(', ']': '[', '}': '{'}
    
    for caracter in expresion:
        # Si es un símbolo de apertura, lo metemos a la pila
        if caracter in "([{":
            pila.push(caracter)
        # Si es un símbolo de cierre
        elif caracter in ")]}":
            # Si la pila está vacía, hay un cierre de más
            if pila.is_empty():
                return False
            
            # Sacamos el último símbolo de apertura
            tope = pila.pop()
            
            # Verificamos si corresponde al símbolo de cierre actual
            if tope != pares[caracter]:
                return False
                
    # Si al final la pila está vacía, todo estaba balanceado
    return pila.is_empty()

# Pruebas
assert parentesis_balanceados("{[()]}") == True
assert parentesis_balanceados("([)]") == False
assert parentesis_balanceados("((())") == False
```

### Ejemplo 2: Convertidor de decimal a binario
Utilizamos una pila para almacenar los residuos de las divisiones sucesivas por 2.

```python
def decimal_a_binario(numero: int) -> str:
    """Convierte un número decimal a su representación binaria (string)."""
    if numero == 0:
        return "0"
        
    pila_residuos = Pila()
    
    # Divisiones sucesivas
    while numero > 0:
        residuo = numero % 2
        pila_residuos.push(residuo)
        numero = numero // 2
        
    # Construimos el string binario sacando de la pila
    binario_str = ""
    while not pila_residuos.is_empty():
        binario_str += str(pila_residuos.pop())
        
    return binario_str

# Pruebas
assert decimal_a_binario(42) == "101010"
assert decimal_a_binario(255) == "11111111"
```

### Ejemplo 3: Inversor de cadenas
Al meter los caracteres en una pila y luego sacarlos, se invierte el orden.

```python
def invertir_cadena(cadena: str) -> str:
    """Invierte una cadena de texto usando una pila."""
    pila = Pila()
    
    # Meter caracteres a la pila
    for caracter in cadena:
        pila.push(caracter)
        
    # Sacar caracteres de la pila
    cadena_invertida = ""
    while not pila.is_empty():
        cadena_invertida += pila.pop()
        
    return cadena_invertida

# Pruebas
assert invertir_cadena("Estructuras") == "sarutcurtsE"
assert invertir_cadena("Python") == "nohtyP"
```

### Ejemplo 4: Evaluador de expresión postfija (RPN)
Notación Polaca Inversa. En lugar de `3 + 4`, escribimos `3 4 +`. Las pilas son ideales para esto.

```python
def evaluar_postfija(expresion: str) -> float:
    """Evalúa una expresión matemática en notación postfija."""
    pila = Pila()
    tokens = expresion.split()
    
    for token in tokens:
        if token in "+-*/":
            # Sacamos los dos últimos operandos
            op2 = float(pila.pop()) # ¡Ojo! El primero en salir es el 2do operando
            op1 = float(pila.pop())
            
            # Evaluamos
            if token == '+': resultado = op1 + op2
            elif token == '-': resultado = op1 - op2
            elif token == '*': resultado = op1 * op2
            elif token == '/': resultado = op1 / op2
                
            pila.push(resultado)
        else:
            # Es un número, lo metemos a la pila
            pila.push(float(token))
            
    return pila.pop()

# Pruebas ( 3 4 + 2 *  --> (3+4)*2 = 14 )
assert evaluar_postfija("3 4 + 2 *") == 14.0
# ( 5 1 2 + 4 * + 3 - --> 5 + ((1+2)*4) - 3 = 14 )
assert evaluar_postfija("5 1 2 + 4 * + 3 -") == 14.0
```

---

## 5. Práctica en Clase

### Ejercicio 1: Limpiar Pila
**Enunciado:** Escribe una función que reciba una pila y la vacíe por completo, retornando cuántos elementos fueron eliminados.
```python
def vaciar_pila(pila: Pila) -> int:
    contador = 0
    while not pila.is_empty():
        pila.pop()
        contador += 1
    return contador
```

### Ejercicio 2: Tope y Fondo
**Enunciado:** Modifica la clase `PilaConNodos` para que tenga un método `bottom()` que retorne el elemento en el fondo de la pila sin eliminarlo, en $O(1)$.
*Solución sugerida:* Añadir un atributo `_fondo` en la clase y actualizarlo únicamente cuando el `_size` pasa de 0 a 1 (primer `push`).

### Ejercicio 3: Copiar Pila
**Enunciado:** Crea una función que reciba una pila y retorne una nueva pila con exactamente los mismos elementos y en el mismo orden. La pila original debe quedar igual que al principio. (Pista: puedes usar una pila auxiliar).
```python
def copiar_pila(pila_original: Pila) -> Pila:
    pila_aux = Pila()
    pila_copia = Pila()
    
    # Vaciar a auxiliar (se invierte)
    while not pila_original.is_empty():
        pila_aux.push(pila_original.pop())
        
    # Vaciar de auxiliar a original y copia (se restaura el orden)
    while not pila_aux.is_empty():
        elemento = pila_aux.pop()
        pila_original.push(elemento)
        pila_copia.push(elemento)
        
    return pila_copia
```

### Ejercicio 4: Convertidor a Base N
**Enunciado:** Modifica el ejemplo de Decimal a Binario para que reciba cualquier base entre 2 y 16 y haga la conversión.
```python
def decimal_a_base_n(numero: int, base: int) -> str:
    digitos = "0123456789ABCDEF"
    pila = Pila()
    
    if numero == 0: return "0"
    
    while numero > 0:
        pila.push(digitos[numero % base])
        numero //= base
        
    resultado = ""
    while not pila.is_empty():
        resultado += pila.pop()
    return resultado
```

---

## 6. Tarea / Homework
*(Resuelve estos ejercicios en tu propio Jupyter Notebook. Recuerda incluir aserciones para probar tu código).*

1.  **Palíndromos con Pilas:** Escribe una función que use una pila para determinar si una frase (ignorando espacios y mayúsculas) es un palíndromo (se lee igual de izquierda a derecha que de derecha a izquierda).
2.  **Ordenar una Pila:** Escribe un algoritmo que ordene una pila de números enteros de menor (tope) a mayor (fondo). *Restricción:* Solo puedes usar otra pila auxiliar y variables simples, no puedes usar listas o arrays.
3.  **Eliminador de Elementos:** Escribe una función `eliminar_elemento(pila, valor)` que quite todas las ocurrencias de `valor` en la pila, manteniendo el orden relativo de los demás elementos.
4.  **Min Stack:** Implementa una clase `MinPila` que soporte `push`, `pop`, `peek`, y además un método `get_min()` que retorne el elemento más pequeño de la pila. Todas las operaciones deben ser $O(1)$. *(Pista: considera usar internamente dos pilas).*
5.  **Ruta Absoluta Simplificada:** (Problema estilo LeetCode). Dada una ruta de archivo estilo Unix, por ejemplo `"/a/./b/../../c/"`, utiliza una pila para simplificarla a la ruta canónica más corta, que sería `"/c"`. Considera que `.` significa el directorio actual y `..` sube un nivel.

---

## 7. Mini-Proyecto: Editor de Texto con Deshacer/Rehacer

### Enunciado
Construye una clase `EditorTexto` que simule las funciones de escritura y el historial de un editor de texto básico utilizando **dos pilas** (`pila_deshacer` y `pila_rehacer`).

La clase debe soportar los siguientes métodos:
*   `escribir(texto: str)`: Agrega texto al final del documento. Esto se guarda como una acción en el historial.
*   `borrar(n: int)`: Borra los últimos `n` caracteres del documento. Esta acción se guarda en el historial.
*   `deshacer()`: Revierte la última acción (ya sea escritura o borrado) y actualiza el documento.
*   `rehacer()`: Vuelve a aplicar la última acción que fue deshecha.
*   `leer()`: Devuelve el contenido actual del documento.

*Nota:* Cuando el usuario realiza una nueva acción (`escribir` o `borrar`), la pila de `rehacer` debe vaciarse por completo.

### Rúbrica (25 Puntos)
*   **5 pts**: La clase inicializa y mantiene correctamente el documento y ambas pilas.
*   **5 pts**: El método `escribir` y `borrar` modifican el texto correctamente y guardan la información necesaria en `pila_deshacer`.
*   **5 pts**: El método `deshacer` funciona correctamente para ambos tipos de acciones pasadas.
*   **5 pts**: El método `rehacer` funciona correctamente y se vacía si hay una nueva acción de usuario.
*   **5 pts**: Código limpio, uso de principios de OOP, docstrings y estilo PEP8. 

---

## 8. Recursos Adicionales
*   [Python Documentation: Usando listas como Pilas](https://docs.python.org/3/tutorial/datastructures.html#using-lists-as-stacks)
*   [Visualgo: Stack & Queue Visualization](https://visualgo.net/en/list)
*   Libro: *Problem Solving with Algorithms and Data Structures using Python* - Capítulo 4.
