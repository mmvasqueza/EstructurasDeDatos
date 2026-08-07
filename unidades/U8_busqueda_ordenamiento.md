# Unidad 8: Búsqueda y Ordenamiento

## 1. Objetivos de Aprendizaje
* Comprender la diferencia entre búsqueda lineal y binaria, y cuándo aplicar cada una.
* Entender la importancia del ordenamiento de datos y cómo afecta el rendimiento de la búsqueda.
* Diferenciar algoritmos in-place y not-in-place, así como algoritmos estables e inestables.
* Implementar y analizar algoritmos de ordenamiento cuadráticos (Burbuja, Selección, Inserción) y logarítmicos (Merge Sort, Quick Sort).
* Analizar la complejidad temporal y espacial (Notación Big-O) de diferentes algoritmos.

## 2. Conceptos Teóricos

### Teoría de Búsqueda
Buscar un elemento es una de las operaciones más fundamentales en informática. 

**Búsqueda Lineal:**
* **Funcionamiento:** Recorre cada elemento de la colección uno por uno desde el principio hasta el final hasta encontrar el elemento deseado.
* **Analogía:** Buscar una palabra en un diccionario pasando página por página desde la letra A hasta la Z.
* **Complejidad:** O(n). Si hay un millón de datos, en el peor caso tomaremos un millón de pasos.

**Búsqueda Binaria:**
* **Requisito:** Los datos **DEBEN ESTAR ORDENADOS**.
* **Funcionamiento:** Divide el espacio de búsqueda a la mitad en cada paso. Compara el elemento central con el valor buscado. Si son iguales, termina. Si es menor, busca en la mitad izquierda. Si es mayor, busca en la mitad derecha.
* **Analogía:** Buscar una palabra en un diccionario abriéndolo a la mitad, viendo si la palabra está antes o después, y repitiendo el proceso con esa mitad.
* **Complejidad:** O(log n). Para un millón de datos, toma como máximo ~20 pasos.

**Diagrama ASCII de Búsqueda Binaria (Buscando 23):**
```text
Array Ordenado: [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
Buscando: 23

Paso 1: [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
         ^                 ^               ^
        L=0               M=4             R=9
        Valor en M = 16. (16 < 23) -> Buscar en mitad derecha.

Paso 2: [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
                           ^       ^       ^
                          L=5     M=7     R=9
        Valor en M = 56. (56 > 23) -> Buscar en mitad izquierda.

Paso 3: [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
                           ^   ^
                          L=5 R=6
                          M=5
        Valor en M = 23. (23 == 23) -> ¡ENCONTRADO en índice 5!
```

### Teoría de Ordenamiento

**¿Por qué es importante ordenar?**
Ordenar los datos permite optimizar búsquedas (habilitando la Búsqueda Binaria), encontrar duplicados fácilmente, y realizar análisis estadísticos (mediana, percentiles) de forma eficiente.

**In-place vs Not-in-place:**
* **In-place:** El algoritmo ordena los elementos dentro de la misma estructura de datos, utilizando memoria extra constante O(1).
* **Not-in-place:** Requiere memoria adicional proporcional a la cantidad de datos (ej. crear listas temporales).

**Estabilidad:**
Un algoritmo es **estable** si mantiene el orden relativo de elementos con valores iguales. 
Ejemplo: Ordenar `[(Juan, 90), (Ana, 90)]` por nota. Si es estable, Juan seguirá antes que Ana. Si no es estable, Ana podría quedar antes que Juan.

**Tabla Comparativa (Big-O)**

| Algoritmo | Mejor | Promedio | Peor | Estable | In-place |
|-----------|-------|----------|------|---------|----------|
| Burbuja | O(n) | O(n²) | O(n²) | Sí | Sí |
| Selección | O(n²) | O(n²) | O(n²) | No | Sí |
| Inserción | O(n) | O(n²) | O(n²) | Sí | Sí |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | Sí | No |
| Quick Sort | O(n log n) | O(n log n) | O(n²) | No | Sí |

## 3. Implementación en Python (OOP)

```python
class Buscador:
    """Clase utilitaria para algoritmos de búsqueda."""
    
    @staticmethod
    def busqueda_lineal(lista: list, objetivo) -> int:
        """
        Realiza búsqueda lineal en una lista.
        Retorna el índice del elemento o -1 si no lo encuentra.
        """
        for i, elemento in enumerate(lista):
            if elemento == objetivo:
                return i
        return -1
        
    @staticmethod
    def busqueda_binaria(lista: list, objetivo) -> int:
        """
        Realiza búsqueda binaria en una lista ordenada.
        Retorna el índice del elemento o -1 si no lo encuentra.
        """
        izquierda = 0
        derecha = len(lista) - 1
        
        while izquierda <= derecha:
            medio = (izquierda + derecha) // 2
            
            if lista[medio] == objetivo:
                return medio
            elif lista[medio] < objetivo:
                izquierda = medio + 1
            else:
                derecha = medio - 1
                
        return -1


class Ordenador:
    """Clase con métodos estáticos para algoritmos de ordenamiento."""
    
    @staticmethod
    def burbuja(lista: list) -> list:
        """Ordenamiento de Burbuja (Bubble Sort)"""
        n = len(lista)
        arr = lista.copy()
        
        for i in range(n):
            intercambio = False
            for j in range(0, n - i - 1):
                if arr[j] > arr[j + 1]:
                    # Intercambio
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    intercambio = True
            
            # Si no hubo intercambios, la lista ya está ordenada
            if not intercambio:
                break
        return arr

    @staticmethod
    def seleccion(lista: list) -> list:
        """Ordenamiento por Selección (Selection Sort)"""
        arr = lista.copy()
        n = len(arr)
        
        for i in range(n):
            min_idx = i
            for j in range(i + 1, n):
                if arr[j] < arr[min_idx]:
                    min_idx = j
                    
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
            
        return arr

    @staticmethod
    def insercion(lista: list) -> list:
        """Ordenamiento por Inserción (Insertion Sort)"""
        arr = lista.copy()
        for i in range(1, len(arr)):
            clave = arr[i]
            j = i - 1
            
            # Mover elementos mayores que clave una posición adelante
            while j >= 0 and clave < arr[j]:
                arr[j + 1] = arr[j]
                j -= 1
            arr[j + 1] = clave
            
        return arr

    @staticmethod
    def merge_sort(lista: list) -> list:
        """Ordenamiento por Mezcla (Merge Sort) - Recursivo"""
        if len(lista) <= 1:
            return lista
            
        medio = len(lista) // 2
        mitad_izq = lista[:medio]
        mitad_der = lista[medio:]
        
        mitad_izq = Ordenador.merge_sort(mitad_izq)
        mitad_der = Ordenador.merge_sort(mitad_der)
        
        return Ordenador._merge(mitad_izq, mitad_der)
        
    @staticmethod
    def _merge(izq: list, der: list) -> list:
        """Función auxiliar para mezclar dos listas ordenadas"""
        resultado = []
        i = j = 0
        
        while i < len(izq) and j < len(der):
            if izq[i] <= der[j]:
                resultado.append(izq[i])
                i += 1
            else:
                resultado.append(der[j])
                j += 1
                
        # Agregar los elementos restantes
        resultado.extend(izq[i:])
        resultado.extend(der[j:])
        
        return resultado

    @staticmethod
    def quick_sort(lista: list) -> list:
        """Ordenamiento Rápido (Quick Sort) - Recursivo"""
        if len(lista) <= 1:
            return lista
        else:
            pivote = lista[len(lista) // 2]
            menores = [x for x in lista if x < pivote]
            medios = [x for x in lista if x == pivote]
            mayores = [x for x in lista if x > pivote]
            
            return Ordenador.quick_sort(menores) + medios + Ordenador.quick_sort(mayores)
```

## 4. Ejemplos Resueltos

**Ejemplo 1: Ordenando cartas con Burbuja**
```python
cartas = [7, 2, 9, 1, 5]
# Trazas de Burbuja:
# [7, 2, 9, 1, 5] -> 7 y 2 -> [2, 7, 9, 1, 5]
# [2, 7, 9, 1, 5] -> 7 y 9 -> OK
# [2, 7, 9, 1, 5] -> 9 y 1 -> [2, 7, 1, 9, 5]
# [2, 7, 1, 9, 5] -> 9 y 5 -> [2, 7, 1, 5, 9] (Fin pasada 1)
print(f"Burbuja: {Ordenador.burbuja(cartas)}")
```

**Ejemplo 2: Selección del más pequeño**
```python
notas = [85, 42, 99, 12, 73]
# Encuentra 12 -> intercambia con 85 -> [12, 42, 99, 85, 73]
# Encuentra 42 -> intercambia con 42 -> OK
# Encuentra 73 -> intercambia con 99 -> [12, 42, 73, 85, 99]
print(f"Selección: {Ordenador.seleccion(notas)}")
```

**Ejemplo 3: Búsqueda de Empleado (Binaria)**
```python
ids = [101, 205, 308, 412, 599, 610, 702]
id_buscado = 599
indice = Buscador.busqueda_binaria(ids, id_buscado)
print(f"Empleado con ID {id_buscado} encontrado en índice: {indice}")
```

**Ejemplo 4: Ordenamiento de miles de datos (Quick Sort)**
```python
import random
datos_masivos = [random.randint(1, 1000) for _ in range(100)]
# QuickSort es eficiente incluso para miles de elementos
datos_ordenados = Ordenador.quick_sort(datos_masivos)
print(f"Primeros 5: {datos_ordenados[:5]}")
```

## 5. Práctica en Clase

**Ejercicio 1:** 
Dado el arreglo `A = [5, 2, 4, 6, 1, 3]`, ¿cuántos intercambios realiza el algoritmo de Inserción para ordenarlo completamente?

*Solución:*
Paso 1: `[5, 2, 4, 6, 1, 3]` -> inserta 2 -> `[2, 5, 4, 6, 1, 3]` (1 intercambio)
Paso 2: inserta 4 -> `[2, 4, 5, 6, 1, 3]` (1 intercambio)
Paso 3: inserta 6 -> `[2, 4, 5, 6, 1, 3]` (0)
Paso 4: inserta 1 -> `[1, 2, 4, 5, 6, 3]` (4 intercambios)
Paso 5: inserta 3 -> `[1, 2, 3, 4, 5, 6]` (3 intercambios)
Total: 9 intercambios.

**Ejercicio 2:** 
Implementa una modificación a `Buscador.busqueda_binaria` que retorne la cantidad de iteraciones (pasos) que le tomó encontrar o no el número.

*Solución:*
```python
def busqueda_binaria_pasos(lista, objetivo):
    izquierda, derecha = 0, len(lista) - 1
    pasos = 0
    while izquierda <= derecha:
        pasos += 1
        medio = (izquierda + derecha) // 2
        if lista[medio] == objetivo:
            return medio, pasos
        elif lista[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return -1, pasos
```

**Ejercicio 3:**
¿Por qué preferir Merge Sort sobre Quick Sort si ambos son O(n log n) en promedio?
*Solución:* Merge Sort garantiza O(n log n) en el peor caso, mientras que Quick Sort puede decaer a O(n²) si elegimos malos pivotes. Además, Merge Sort es estable, lo que preserva el orden de elementos iguales.

**Ejercicio 4:**
Usando `Ordenador.insercion`, ordena alfabéticamente la lista `["Manzana", "Pera", "Kiwi", "Fresa", "Uva"]`.

*Solución:*
```python
frutas = ["Manzana", "Pera", "Kiwi", "Fresa", "Uva"]
print(Ordenador.insercion(frutas))
# Resultado: ['Fresa', 'Kiwi', 'Manzana', 'Pera', 'Uva']
```

## 6. Tarea / Homework

1. Implementa una búsqueda lineal que encuentre TODAS las ocurrencias de un elemento en una lista y retorne una lista de índices.
2. Modifica el algoritmo de Selección para que ordene de forma DESCENDENTE.
3. Dado un archivo `estudiantes.csv` (formato: `Nombre,Nota`), carga los datos, ordénalos por nota usando Burbuja, y luego usa Búsqueda Binaria para encontrar un estudiante con nota exacta de 85.
4. Explica con tus palabras y un diagrama por qué Quick Sort se vuelve O(n²) cuando la lista ya está ordenada y siempre elegimos el primer elemento como pivote.
5. Crea una función híbrida `smart_sort(lista)` que evalúe si la longitud de la lista es <= 15 use Inserción, y si es mayor, use Quick Sort.

## 7. Mini-Proyecto

**Enunciado: Analizador de Rendimiento**
Tu objetivo es construir una clase `PerformanceAnalyzer` que mida el tiempo real que toman diferentes algoritmos de ordenamiento en Python. Deberás generar listas de números enteros aleatorios de diferentes tamaños (1000, 5000, 10000, 50000). El programa debe:
1. Ejecutar Burbuja, Selección, Inserción, Merge Sort, Quick Sort y el método nativo `list.sort()` para cada tamaño.
2. Usar el módulo `time` (`time.perf_counter()`) para medir la duración de cada ordenamiento.
3. Imprimir en consola una tabla comparativa ASCII con los tiempos (en segundos) obtenidos.

*Nota:* Asegúrate de pasar a cada algoritmo una *copia* de la misma lista para una comparación justa.

**Rúbrica (100 pts):**
* Implementación correcta de algoritmos en clase separada (20 pts)
* Generación correcta de arreglos aleatorios (10 pts)
* Medición de tiempo precisa y justa usando copias de listas (30 pts)
* Formateo e impresión de la tabla ASCII (20 pts)
* Reporte escrito de conclusiones (¿Por qué burbuja es tan lento en 50000? ¿Qué pasa con list.sort()?) (20 pts)

## 8. Recursos Adicionales
* VisuAlgo: Sorting (https://visualgo.net/en/sorting)
* Python Time module documentation
* Toptal Sorting Algorithms Animations
