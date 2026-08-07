# Unidad 2: Complejidad Algorítmica y Notación Big-O

## 1. Objetivos de Aprendizaje
- Comprender qué hace a un algoritmo eficiente en términos de tiempo y espacio.
- Dominar la Notación Big-O y saber clasificar algoritmos comunes.
- Aplicar las reglas para calcular la complejidad algorítmica de fragmentos de código.
- Identificar y diferenciar los escenarios de mejor caso, peor caso y caso promedio.

## 2. Conceptos Teóricos

### ¿Qué es la eficiencia de un algoritmo?
Al programar, a menudo hay múltiples maneras de resolver un problema. La **eficiencia** nos permite comparar estas soluciones objetivamente sin depender de la velocidad de la computadora. Evaluamos:
- **Complejidad de Tiempo:** ¿Cuánto tardará en ejecutarse a medida que crecen los datos?
- **Complejidad de Espacio:** ¿Cuánta memoria extra necesita para ejecutarse?

*Analogía:* Si tienes que buscar un libro en una biblioteca desordenada, te tomará mucho tiempo (baja eficiencia de tiempo). Si ordenas todos los libros, los encontrarás rápido, pero tal vez necesites más estantes para clasificarlos (trade-off entre tiempo y espacio).

### Notación Big-O
La notación Big-O describe el **límite superior** del tiempo de ejecución o espacio requerido; es decir, cómo se comporta el algoritmo en el peor de los casos cuando los datos (N) tienden a infinito.

**Principales Complejidades:**
- **O(1) - Constante:** Siempre toma el mismo tiempo, sin importar N (ej. acceder al primer elemento de una lista).
- **O(log n) - Logarítmica:** Muy rápida; el problema se reduce a la mitad en cada paso (ej. buscar en un diccionario ordenado).
- **O(n) - Lineal:** Crece proporcionalmente a N (ej. leer un libro página por página).
- **O(n log n) - Linealítmica:** Algoritmos de ordenamiento eficientes como Merge Sort.
- **O(n²) - Cuadrática:** Bucle dentro de un bucle; lenta para datos grandes (ej. comparar cada carta de un mazo con todas las demás).
- **O(2^n) - Exponencial:** Extremadamente lenta, típicamente usada en fuerza bruta o recursión sin optimizar.

### Diagrama ASCII comparativo de crecimiento

```text
Costo (Operaciones / Tiempo)
|                                                 O(2^n) / O(n!)
|                                              . '
|                                           . '    O(n^2)
|                                        . '    . '
|                                     . '    . '
|                                  . '    . '      O(n log n)
|                               . '    . '      . ' 
|                            . '    . '      . '
|                         . '    . '      . '      O(n)
|                      . '    . '      . '      . '
|                   . '    . '      . '      . '
|                . '    . '      . '      . '
|             . '    . '      . '      . '         O(log n)
|          . '    . '      . '      . '      . ' . ' . ' . ' . '
|       . '    . '      . '      . '      . '
|------------------------------------------------------- O(1)
|_______________________________________________________ Tamaño de Datos (N)
```

### Reglas para calcular Big-O
1. **Ignorar constantes:** O(2N) se convierte en O(N).
2. **Ignorar términos no dominantes:** O(N² + N) se convierte en O(N²) porque cuando N es muy grande, el N² domina completamente.

### Mejor, Peor y Caso Promedio
- **Mejor caso:** El escenario más optimista (ej. en una búsqueda secuencial, el elemento es el primero).
- **Peor caso:** El escenario más pesimista (el elemento es el último o no existe). **(El más importante en Big-O)**
- **Caso promedio:** Comportamiento esperado en general, matemáticamente promediado.

## 3. Implementación en Python

```python
import time
import random

# Decorador para medir el tiempo de ejecución
def medir_tiempo(func):
    def wrapper(*args, **kwargs):
        inicio = time.time()
        resultado = func(*args, **kwargs)
        fin = time.time()
        print(f"La función {func.__name__} tardó {fin - inicio:.6f} segundos.")
        return resultado
    return wrapper

class AnalizadorComplejidad:
    """Clase orientada a objetos para analizar distintos tipos de complejidad"""
    
    def __init__(self, datos):
        self.datos = datos

    @medir_tiempo
    def ejemplo_constante(self):
        """O(1) - Acceder al primer elemento"""
        if self.datos:
            return self.datos[0]
        return None

    @medir_tiempo
    def ejemplo_lineal(self, valor_buscar):
        """O(n) - Buscar un elemento uno por uno"""
        for elemento in self.datos:
            if elemento == valor_buscar:
                return True
        return False

    @medir_tiempo
    def ejemplo_cuadratico(self):
        """O(n²) - Imprimir todos los pares posibles (simulado sumando)"""
        n = len(self.datos)
        suma = 0
        for i in range(n):
            for j in range(n):
                suma += self.datos[i] + self.datos[j]
        return suma
```

## 4. Ejemplos Resueltos

### Ejemplo 1: Búsqueda lineal → O(n)
```python
def busqueda_lineal(lista, objetivo):
    """Verifica cada elemento secuencialmente. Complejidad: O(n)"""
    for i in range(len(lista)):
        if lista[i] == objetivo:
            return i # Retorna el índice
    return -1
    
# Prueba con assert
assert busqueda_lineal([10, 20, 30, 40], 30) == 2
```

### Ejemplo 2: Búsqueda binaria → O(log n)
```python
def busqueda_binaria(lista_ordenada, objetivo):
    """Divide a la mitad en cada paso. Complejidad: O(log n)"""
    izquierda = 0
    derecha = len(lista_ordenada) - 1
    
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if lista_ordenada[medio] == objetivo:
            return medio
        elif lista_ordenada[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return -1

assert busqueda_binaria([10, 20, 30, 40, 50], 40) == 3
```

### Ejemplo 3: Suma de matriz → O(n²)
```python
def suma_matriz_cuadrada(matriz):
    """Recorre filas y columnas de una matriz NxN. Complejidad: O(n²)"""
    total = 0
    for fila in matriz:
        for elemento in fila:
            total += elemento
    return total

matriz = [
    [1, 2],
    [3, 4]
]
assert suma_matriz_cuadrada(matriz) == 10
```

### Ejemplo 4: Fibonacci recursivo → O(2^n)
```python
def fibonacci_recursivo(n):
    """Calcula el n-ésimo número de Fibonacci. Complejidad: O(2^n)"""
    if n <= 1:
        return n
    return fibonacci_recursivo(n-1) + fibonacci_recursivo(n-2)

assert fibonacci_recursivo(5) == 5
assert fibonacci_recursivo(6) == 8
```

## 5. Práctica en Clase

### Ejercicio Guiado 1
**Pregunta:** ¿Cuál es la complejidad Big-O del siguiente código?
```python
def misterio(n):
    for i in range(100):
        print("Hola")
```
**Solución:** O(1). Aunque hay un bucle de 100 iteraciones, este número es fijo (constante) y no depende de `n`.

### Ejercicio Guiado 2
**Pregunta:** Calcula la complejidad de este fragmento:
```python
def ejemplo_mixto(lista):
    # Parte A
    for x in lista:
        print(x)
        
    # Parte B
    for i in range(len(lista)):
        for j in range(len(lista)):
            print(i, j)
```
**Solución:** La Parte A es O(n). La Parte B es O(n²). Sumamos: O(n + n²). Aplicando reglas (eliminar término no dominante), la respuesta final es **O(n²)**.

### Ejercicio Guiado 3
**Pregunta:** Escribe una función O(1) que determine si una lista es par.
**Solución:** 
```python
def longitud_es_par(lista):
    return len(lista) % 2 == 0
```

### Ejercicio Guiado 4
**Pregunta:** ¿Cuál es el peor caso para la búsqueda en un diccionario/hash map?
**Solución:** Normalmente es O(1), pero el peor caso es **O(n)** cuando todas las llaves colisionan (hash collision).

### Ejercicio Guiado 5
**Pregunta:** ¿Cuál es la complejidad espacial de crear una lista duplicada?
```python
def duplicar(lista):
    nueva = []
    for elem in lista:
        nueva.append(elem * 2)
    return nueva
```
**Solución:** O(n), porque creamos una nueva lista proporcional al tamaño de la lista de entrada.

## 6. Tarea / Homework
*(Resuelve por tu cuenta. Indica la complejidad temporal y espacial en notación Big-O)*

1. Analiza el siguiente código y da su Big-O temporal:
   ```python
   def funcion_1(n):
       for i in range(n):
           for j in range(10):
               print(i+j)
   ```
2. Analiza el siguiente código y da su Big-O temporal:
   ```python
   def funcion_2(lista1, lista2):
       for x in lista1:
           print(x)
       for y in lista2:
           print(y)
   ```
3. Crea una clase `Buscador` que reciba una lista. Implementa un método que encuentre el máximo valor en O(n).
4. ¿Cuál es el mejor caso y peor caso para una función que ordena una lista revisando si ya está ordenada?
5. Explica con tus palabras por qué O(n log n) es preferible a O(n²) cuando se manejan miles de datos.

## 7. Mini-Proyecto: Comparador de Algoritmos
**Enunciado:** 
Vas a crear un script orientado a objetos que compare experimentalmente el tiempo de ejecución de algoritmos con distintas complejidades. Debes implementar un problema clásico: "Contar cuántos números pares hay" usando distintos enfoques, o cualquier otro de tu elección, pero debes tener tres métodos en tu clase que representen O(n), O(n²) (puedes simularlo haciendo trabajo extra inútil para fines académicos) y mostrar sus tiempos tabulados.

**Requisitos:**
- Crea la clase `Benchmarker`
- Métodos con implementaciones O(n) y O(n²).
- Usar tamaños de N variables (ej: 100, 1000, 10000).
- Sin dependencias (no matplotlib), en su lugar, "grafica" usando caracteres en consola (imprimiendo '*' proporcional al tiempo o simplemente imprimiendo una tabla ordenada con `.format()`).

**Rúbrica:**
- Correcta implementación POO (20%)
- Algoritmos correctamente clasificados en Big-O (30%)
- Lógica de medición de tiempos usando `time` (30%)
- Visualización ASCII / Tabular clara de resultados (20%)

## 8. Recursos Adicionales
- Big-O Cheat Sheet: https://www.bigocheatsheet.com/
- Python `time` module documentation
- Libro recomendado: *Cracking the Coding Interview* (Capítulo sobre Big-O)
