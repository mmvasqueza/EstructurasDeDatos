# Unidad 6: Tablas Hash y Diccionarios

## 1. Objetivos de Aprendizaje
- Comprender el concepto de función hash y cómo mapea claves a índices.
- Identificar y manejar colisiones mediante encadenamiento y sondeo lineal.
- Implementar una Tabla Hash desde cero utilizando Programación Orientada a Objetos en Python.
- Analizar la complejidad algorítmica de las tablas hash y entender por qué los diccionarios de Python son tan eficientes.
- Aplicar tablas hash para resolver problemas comunes como conteo de frecuencias y cachés.

## 2. Conceptos Teóricos

### ¿Qué es una Función Hash?
Imagina que eres el encargado de un inmenso estacionamiento. Si asignas los espacios secuencialmente, para encontrar el auto de alguien tendrías que buscar fila por fila (O(n)). Pero, ¿qué pasaría si tuvieras una fórmula mágica que, al darle la placa del auto, te dijera *exactamente* en qué cajón está estacionado? ¡Eso es una **función hash**!

Una función hash toma un dato de entrada (una llave) y devuelve un número entero (un índice) dentro de un rango específico.
Propiedades ideales:
1. **Determinística**: La misma llave siempre produce el mismo índice.
2. **Distribución uniforme**: Las llaves deben distribuirse uniformemente en todos los índices para evitar agrupamientos.
3. **Eficiente**: Debe ser rápida de calcular.

### Estructura de una Tabla Hash
Una tabla hash es un arreglo de "cubetas" (buckets) donde almacenamos pares `(llave, valor)`. El índice de la cubeta se calcula usando la función hash.

```ascii
 Llave          Función Hash        Índice      Tabla Hash (Arreglo)
 "Ana"    -->   hash("Ana") % 5  -->   2        0: [ ]
 "Beto"   -->   hash("Beto") % 5 -->   4        1: [ ]
 "Cata"   -->   hash("Cata") % 5 -->   2        2: [ ("Ana", 25) ]  <-- ¡Colisión!
 "Luis"   -->   hash("Luis") % 5 -->   0        3: [ ]
                                                4: [ ("Beto", 30) ]
```

### Manejo de Colisiones
¿Qué pasa si dos llaves diferentes dan el mismo índice (como "Ana" y "Cata")? Esto es una **colisión**. Hay dos formas principales de resolverlo:

1. **Encadenamiento (Chaining)**: Cada índice del arreglo contiene una lista (u otra estructura). Si hay colisión, simplemente agregamos el nuevo elemento a la lista de ese índice.
2. **Sondeo Lineal (Linear Probing)**: Si el índice está ocupado, buscamos el siguiente índice disponible (índice + 1, índice + 2...) hasta encontrar un espacio vacío.

### Factor de Carga y Redimensionamiento
El **factor de carga** (load factor) mide qué tan llena está la tabla: `Elementos / Tamaño Total`.
Si el factor de carga es muy alto, habrá muchas colisiones y el rendimiento bajará. La solución es **redimensionar** (rehashing): crear una tabla más grande (generalmente el doble) y reubicar todos los elementos actuales.

### ¿Por qué los diccionarios de Python (dict) son tan rápidos?
Los `dict` de Python están implementados internamente como tablas hash altamente optimizadas. Su función hash está diseñada en C, utilizan una variante de sondeo (open addressing) y se redimensionan dinámicamente, garantizando búsquedas e inserciones en tiempo `O(1)` (promedio).

### Complejidad
- **Promedio**: Inserción O(1), Búsqueda O(1), Eliminación O(1).
- **Peor Caso** (cuando todo colisiona): O(n).

### Aplicaciones
- Cachés y memorización (almacenar resultados de operaciones costosas).
- Índices de bases de datos.
- Conjuntos (`set` en Python).
- Contadores de frecuencias y diccionarios de traducciones.

## 3. Implementación en Python

```python
class TablaHash:
    """Implementación de Tabla Hash con resolución de colisiones por encadenamiento."""
    
    def __init__(self, capacidad_inicial: int = 10):
        self.capacidad = capacidad_inicial
        self.tamano = 0
        # Cada bucket es una lista vacía para manejar colisiones
        self.buckets = [[] for _ in range(self.capacidad)]
        
    def _hash(self, llave: str) -> int:
        """Función hash simple para strings."""
        hash_val = 0
        for char in llave:
            hash_val += ord(char)
        return hash_val % self.capacidad
        
    def insertar(self, llave: str, valor: any) -> None:
        """Inserta o actualiza un par llave-valor."""
        indice = self._hash(llave)
        bucket = self.buckets[indice]
        
        # Buscar si la llave ya existe para actualizarla
        for i, (k, v) in enumerate(bucket):
            if k == llave:
                bucket[i] = (llave, valor)
                return
                
        # Si no existe, agregarla al bucket
        bucket.append((llave, valor))
        self.tamano += 1
        
        # Opcional: Redimensionar si el factor de carga es alto
        if self.factor_carga() > 0.7:
            self._redimensionar()
            
    def buscar(self, llave: str) -> any:
        """Busca un valor por su llave. Retorna None si no existe."""
        indice = self._hash(llave)
        bucket = self.buckets[indice]
        for k, v in bucket:
            if k == llave:
                return v
        return None
        
    def eliminar(self, llave: str) -> bool:
        """Elimina un par llave-valor. Retorna True si se eliminó, False si no."""
        indice = self._hash(llave)
        bucket = self.buckets[indice]
        for i, (k, v) in enumerate(bucket):
            if k == llave:
                del bucket[i]
                self.tamano -= 1
                return True
        return False
        
    def factor_carga(self) -> float:
        return self.tamano / self.capacidad
        
    def _redimensionar(self) -> None:
        """Duplica la capacidad y reubica los elementos."""
        viejos_buckets = self.buckets
        self.capacidad *= 2
        self.tamano = 0
        self.buckets = [[] for _ in range(self.capacidad)]
        
        for bucket in viejos_buckets:
            for k, v in bucket:
                self.insertar(k, v)

class TablaHashLineal:
    """Implementación de Tabla Hash con resolución de colisiones por sondeo lineal."""
    
    def __init__(self, capacidad_inicial: int = 10):
        self.capacidad = capacidad_inicial
        self.tamano = 0
        self.llaves = [None] * self.capacidad
        self.valores = [None] * self.capacidad
        
    def _hash(self, llave: str) -> int:
        return sum(ord(c) for c in llave) % self.capacidad
        
    def insertar(self, llave: str, valor: any) -> None:
        if self.tamano == self.capacidad:
            raise Exception("Tabla Hash llena (redimensionamiento no implementado)")
            
        indice = self._hash(llave)
        
        # Sondeo lineal
        while self.llaves[indice] is not None:
            if self.llaves[indice] == llave:
                self.valores[indice] = valor # Actualizar
                return
            indice = (indice + 1) % self.capacidad
            
        self.llaves[indice] = llave
        self.valores[indice] = valor
        self.tamano += 1
```

## 4. Ejemplos Resueltos

### Ejemplo 1: Contador de frecuencia de palabras
Contaremos cuántas veces aparece cada palabra en un texto, simulando una tabla hash nativa con un `dict` (que por debajo es una tabla hash).

```python
class ContadorPalabras:
    @staticmethod
    def contar(texto: str) -> dict:
        frecuencias = {}
        # Limpieza básica
        palabras = texto.lower().replace('.', '').replace(',', '').split()
        
        for palabra in palabras:
            if palabra in frecuencias:
                frecuencias[palabra] += 1
            else:
                frecuencias[palabra] = 1
        return frecuencias

# Prueba
texto = "El perro de San Roque no tiene rabo porque el perro lo ha cortado"
print(ContadorPalabras.contar(texto))
# {'el': 2, 'perro': 2, 'de': 1, 'san': 1, 'roque': 1, 'no': 1, 'tiene': 1, ...}
```

### Ejemplo 2: Verificador de Anagramas
Dos palabras son anagramas si tienen exactamente las mismas letras con las mismas frecuencias.

```python
class VerificadorAnagramas:
    @staticmethod
    def son_anagramas(palabra1: str, palabra2: str) -> bool:
        if len(palabra1) != len(palabra2):
            return False
            
        conteo = {}
        
        # Sumamos las letras de la primera palabra
        for letra in palabra1:
            conteo[letra] = conteo.get(letra, 0) + 1
            
        # Restamos las letras de la segunda palabra
        for letra in palabra2:
            if letra not in conteo:
                return False
            conteo[letra] -= 1
            if conteo[letra] < 0:
                return False
                
        return True

assert VerificadorAnagramas.son_anagramas("roma", "amor") == True
assert VerificadorAnagramas.son_anagramas("perro", "gato") == False
```

### Ejemplo 3: Caché LRU Simple (Least Recently Used)
Un caché usa una estructura tipo hash para almacenar resultados recientes y recuperarlos en O(1).

```python
class CacheSimple:
    def __init__(self, capacidad: int):
        self.capacidad = capacidad
        self.cache = {}
        self.orden = [] # Para saber cuál es el más antiguo
        
    def obtener(self, llave: str):
        if llave in self.cache:
            # Actualizar como recientemente usado
            self.orden.remove(llave)
            self.orden.append(llave)
            return self.cache[llave]
        return None
        
    def insertar(self, llave: str, valor: any):
        if llave in self.cache:
            self.orden.remove(llave)
        elif len(self.cache) >= self.capacidad:
            # Eliminar el menos recientemente usado (el primero de la lista)
            vieja_llave = self.orden.pop(0)
            del self.cache[vieja_llave]
            
        self.cache[llave] = valor
        self.orden.append(llave)

# Prueba
cache = CacheSimple(2)
cache.insertar("A", 1)
cache.insertar("B", 2)
cache.obtener("A") # A es ahora más reciente
cache.insertar("C", 3) # Debe expulsar B
assert cache.obtener("B") is None
assert cache.obtener("C") == 3
```

## 5. Práctica en Clase
**Ejercicio 1**: Modifica la clase `TablaHash` para que el método `__str__` muestre el contenido del diccionario de manera amigable.
*Solución Guiada*: Iterar sobre cada bucket e imprimir si no está vacío.

**Ejercicio 2**: Implementa una función que encuentre el primer carácter no repetido en una cadena usando un diccionario.
*Solución*: Iterar una vez para contar frecuencias y otra vez sobre el string original buscando el primer conteo igual a 1.

**Ejercicio 3**: Implementa el redimensionamiento completo en `TablaHashLineal` cuando se llegue a un factor de carga de 0.75.
*Solución*: Al insertar, verificar el `tamano / capacidad`. Si excede, crear nuevas listas de tamaño doble, y re-hash todos los elementos no nulos.

**Ejercicio 4**: Dado un arreglo de enteros, encuentra si existen dos números que sumen un valor `K` (Problema Two Sum). Hazlo en O(n).
*Solución*: Usar un `set` o un `dict`. Por cada número, revisar si `K - numero` está en el hash, si no, agregar el número actual al hash.

## 6. Tarea
1. **Dos Arreglos Similares**: Dados dos arreglos de enteros, encuentra su intersección (los elementos que están en ambos). Tu solución debe ser O(n). No uses `set` integrado, usa dict.
2. **Eliminación Lineal**: Implementa el método `eliminar(llave)` en `TablaHashLineal`. Cuidado con romper el sondeo lineal. Pista: Usa una bandera de "borrado" (Tombstone).
3. **Comprobar Subconjunto**: Dado un arreglo A y un arreglo B, determina si A es subconjunto de B usando tablas hash.
4. **Agrupar Anagramas**: Dada una lista de palabras, agrúpalas de tal forma que todos los anagramas estén en una misma lista. (Ej. `["amor", "perro", "roma"] -> [["amor", "roma"], ["perro"]]`).
5. **Hash Perfecto Cuestionable**: Inventa una función hash para strings que tú consideres que genera muchas colisiones a propósito. Demuéstralo insertando 20 palabras y mostrando la distribución en buckets.

## 7. Mini-Proyecto: Sistema de Registro de Usuarios
**Enunciado**:
Desarrolla un sistema de gestión de usuarios (`SistemaUsuarios`) sin utilizar los diccionarios nativos de Python (`dict`). Debes usar tu propia implementación de `TablaHash`. El sistema debe permitir:
- Registrar un usuario (username, email, password_hash).
- Buscar un usuario por username y mostrar su información.
- Actualizar el email de un usuario.
- Dar de baja (eliminar) a un usuario.
- Mostrar estadísticas: total de usuarios, tamaño de la tabla subyacente y factor de carga.

**Rúbrica (100 puntos):**
- [30 pts] Implementación correcta y funcional de la `TablaHash` subyacente (manejo de colisiones y operaciones CRUD básicas).
- [20 pts] Operaciones de `SistemaUsuarios` (registrar, buscar, actualizar, eliminar) mapean correctamente a métodos de la Tabla Hash.
- [20 pts] Validación de datos (no registrar dos veces el mismo usuario).
- [15 pts] Diseño OOP: separación de responsabilidades entre la clase del sistema y la tabla hash.
- [15 pts] Documentación y comentarios en el código.

## 8. Recursos Adicionales
- [Python Dictionary Implementation (Video)](https://www.youtube.com/watch?v=p33CVV29OG8)
- Libro: "Cracking the Coding Interview" - Capítulo de Data Structures.
- Visualizador de Hashing: visualgo.net/en/hashtable
