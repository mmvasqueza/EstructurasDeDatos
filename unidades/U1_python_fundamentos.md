# Unidad 1: Rasgos Generales de Python
## MSc. Marcelo Vasquez

## 1. Objetivos de Aprendizaje
- Comprender la filosofía de Python y configurar un entorno de desarrollo.
- Manipular variables y tipos de datos básicos utilizando operadores lógicos y matemáticos.
- Controlar el flujo de un programa empleando condicionales, ciclos y funciones.
- Entender y utilizar colecciones de datos (Listas, Tuplas, Conjuntos y Diccionarios).
- Aplicar los principios de Programación Orientada a Objetos (Clases y Objetos).

---

## 2. Conceptos Teóricos y Semana 1

### 2.1. Introducción a Python
Python es un lenguaje interpretado, de alto nivel y tipado dinámico. 
**Analogía:** Imagina que Python es como tener un asistente muy inteligente que habla un lenguaje muy cercano al humano. En lugar de darle instrucciones microscópicas (como a una computadora antigua), le pides cosas de manera directa.

### 2.2. Variables y Tipos de Datos
Las variables son cajas donde guardamos información. En Python no necesitamos decir qué tipo de caja es, Python lo adivina (tipado dinámico).
Tipos principales:
- `int`: Enteros (ej: 5)
- `float`: Decimales (ej: 3.14)
- `str`: Texto o cadenas (ej: "Hola")
- `bool`: Booleanos, Verdadero o Falso (`True` o `False`)
- `None`: La nada, ausencia de valor.

**Diagrama ASCII:**
```text
[Variable 'edad'] ---> ( 20 ) [Tipo: int]
[Variable 'nombre'] -> ( "Juan" ) [Tipo: str]
```

### 2.3. Operadores
- **Aritméticos:** `+` (suma), `-` (resta), `*` (multiplicación), `/` (división real), `//` (división entera), `%` (módulo o residuo).
- **Comparación:** `==` (igual), `!=` (diferente), `<`, `>`, `<=`, `>=`.
- **Lógicos:** `and` (y), `or` (o), `not` (no).

### 2.4. Entrada y Salida (I/O)
- `print()`: Muestra información en pantalla. Las `f-strings` (f"texto {variable}") son la forma moderna de dar formato.
- `input()`: Pide información al usuario por teclado.

### 2.5. Condicionales (if, elif, else)
**Analogía:** Como un guardia de seguridad en un club. Si (`if`) tienes 18 años pasas, sino si (`elif`) estás con tus padres pasas, sino (`else`) te vas a casa.

---

## 3. Implementación en Python (Semana 1)

```python
# === Ejemplo Semana 1 ===

def ejemplo_semana_1():
    # Variables y Tipos
    nombre = "Estudiante" # str
    edad = 19 # int
    promedio = 8.5 # float
    aprobado = True # bool

    # I/O y F-strings
    print(f"Bienvenido {nombre}, tienes {edad} años y tu promedio es {promedio}.")

    # Condicionales
    if promedio >= 9.0:
        print("¡Excelente estudiante!")
    elif promedio >= 6.0:
        print("Aprobaste el semestre.")
    else:
        print("Debes esforzarte más.")
```

---

## 4. Ejemplos Resueltos (Semana 1)

### Ejemplo 1: Calculadora de Índice de Masa Corporal (IMC)
```python
def calcular_imc(peso, altura):
    imc = peso / (altura ** 2)
    if imc < 18.5:
        estado = "Bajo peso"
    elif imc < 25:
        estado = "Normal"
    else:
        estado = "Sobrepeso"
    print(f"Tu IMC es {imc:.2f} ({estado})")
```

### Ejemplo 2: Verificador de Paridad
```python
def es_par(numero):
    if numero % 2 == 0:
        print(f"El número {numero} es PAR.")
    else:
        print(f"El número {numero} es IMPAR.")
```

### Ejemplo 3: Descuento en Tienda
```python
def aplicar_descuento(total_compra):
    if total_compra > 100:
        total = total_compra * 0.9  # 10% descuento
    else:
        total = total_compra
    print(f"Total a pagar: ${total}")
```

---

## 5. Práctica en Clase (Semana 1)
**Ejercicio 1:** Crea una variable entera con el año actual y otra con tu año de nacimiento. Calcula e imprime tu edad.
**Ejercicio 2:** Pide al usuario su nombre usando `input()`. Si el nombre tiene más de 5 letras, imprime "Nombre largo", si no, "Nombre corto".
**Ejercicio 3:** Escribe un pequeño script que pida la temperatura en Celsius y la convierta a Fahrenheit usando la fórmula `F = (C * 9/5) + 32`.

---

## 6. Conceptos Teóricos y Semana 2

### 6.1. Ciclos (for, while, range)
- `for`: Recorre elementos uno por uno (ideal cuando sabemos cuántas veces repetiremos).
- `while`: Repite mientras una condición sea Verdadera (ideal cuando no sabemos cuántas iteraciones habrá).
- `break`: Rompe el ciclo prematuramente.
- `continue`: Salta a la siguiente iteración.

### 6.2. Funciones
**Analogía:** Una función es como una máquina exprimidora. Le pasas naranjas (parámetros o argumentos), hace un proceso, y te devuelve jugo (retorno).

### 6.3. Colecciones
- **Listas:** Colección ordenada y modificable. `[1, 2, 3]`
- **Tuplas:** Colección ordenada pero inmutable (no se puede cambiar). `(1, 2, 3)`
- **Diccionarios:** Pares Clave-Valor. Como un diccionario real donde buscas una palabra (clave) y obtienes su significado (valor). `{"nombre": "Ana"}`
- **Conjuntos (Sets):** Elementos únicos sin orden. `{1, 2, 3}`

### 6.4. Manejo de Errores
El bloque `try/except` previene que nuestro programa colapse al encontrar un error (ej. dividir por cero).

### 6.5. Clases y Objetos (OOP)
**Analogía:** Una Clase es un molde para galletas. Un Objeto es la galleta horneada que creaste con ese molde. El constructor `__init__` son los ingredientes iniciales. `self` es la manera que tiene la galleta de referirse a sí misma.

**Diagrama ASCII:**
```text
  [ CLASE: Coche ]
    - Atributos: color, marca
    - Métodos: arrancar(), frenar()
         |
         v
  [ OBJETO 1 ]       [ OBJETO 2 ]
  color="Rojo"       color="Azul"
  marca="Ford"       marca="Toyota"
```

---

## 7. Implementación en Python (Semana 2)

```python
# === Ejemplo Semana 2: Clases ===

class Estudiante:
    # Constructor
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
        self.calificaciones = [] # Lista vacía

    # Método para agregar nota
    def agregar_nota(self, nota):
        if 0 <= nota <= 10:
            self.calificaciones.append(nota)
        else:
            print("Nota inválida.")

    # Método que retorna el promedio
    def promedio(self):
        if len(self.calificaciones) == 0:
            return 0
        return sum(self.calificaciones) / len(self.calificaciones)
```

---

## 8. Ejemplos Resueltos (Semana 2)

### Ejemplo 1: Ciclo For y Listas
```python
frutas = ["Manzana", "Pera", "Uva"]
for fruta in frutas:
    print(f"Me gusta la {fruta}")
```

### Ejemplo 2: Diccionarios y Excepciones
```python
inventario = {"lapices": 10, "borradores": 5}
try:
    print("Cantidad de plumas:", inventario["plumas"])
except KeyError:
    print("Error: El artículo 'plumas' no existe en el inventario.")
```

### Ejemplo 3: Bucle While con Break
```python
contador = 0
while True:
    contador += 1
    if contador > 5:
        break
    print(f"Conteo: {contador}")
```

---

## 9. Práctica en Clase (Semana 2)
**Ejercicio 1:** Escribe una función `es_primo(n)` que devuelva True si un número es primo. Usa un ciclo for.
**Ejercicio 2:** Crea una lista de números y usa un ciclo while para imprimir sus elementos hasta encontrar un número negativo, luego usa `break`.
**Ejercicio 3:** Crea una clase `Perro` con atributos `nombre` y `raza`, y un método `ladrar()` que imprima "¡Guau, soy [nombre]!".

---

## 10. Tarea / Homework (Semana 1 y 2)
*(Se asume trabajo autónomo, no se incluyen soluciones)*
1. Escribe un programa que solicite un número entero y calcule la suma de todos los números desde 1 hasta ese número usando `range()`.
2. Crea un diccionario para representar los datos de un libro (título, autor, año, páginas) e imprime los valores iterando sobre las claves.
3. Escribe un script que atrape la excepción de ingresar una cadena de texto cuando se espera un entero (`ValueError`) usando `try/except`.
4. Diseña una clase `CuentaBancaria` que inicie con un saldo, tenga métodos para `depositar`, `retirar` (validando que haya fondos suficientes) y mostrar saldo.
5. Crea una lista de tuplas donde cada tupla contenga el nombre de un estudiante y su nota. Recorre la lista y guarda en una nueva lista solo los nombres de los aprobados (>= 6).

---

## 11. Mini-Proyecto: Sistema de Registro de Estudiantes

### Enunciado
Implementa un programa interactivo en consola para gestionar un registro de estudiantes utilizando Programación Orientada a Objetos.

### Requisitos Técnicos
1. **Clase `Estudiante`**:
   - Atributos: `id_estudiante` (int), `nombre` (str), `materias` (diccionario donde la clave es el nombre de la materia y el valor es la nota).
   - Métodos: `matricular_materia(materia)`, `asignar_nota(materia, nota)`, `obtener_promedio()`.
2. **Clase `Registro`**:
   - Atributos: `estudiantes` (lista de objetos Estudiante).
   - Métodos: `agregar_estudiante()`, `buscar_estudiante(id)`, `mostrar_todos()`.
3. **Flujo (Ciclo Principal)**:
   - Debe usar un bucle `while` para mostrar un menú interactivo en la consola con las siguientes opciones:
     1. Agregar estudiante
     2. Matricular materia a estudiante
     3. Asignar nota
     4. Ver promedio de estudiante
     5. Salir
   - Controlar errores con `try/except` (ej. ingresar letras cuando se pide ID).

### Rúbrica de Evaluación (25 Puntos)
- **Implementación Clase Estudiante (5 pts):** Correcto uso de `__init__`, diccionario de materias y método de promedio.
- **Implementación Clase Registro (5 pts):** Uso correcto de la lista de objetos y búsquedas eficaces.
- **Interfaz Consola / Ciclo While (5 pts):** Menú funcional, captura de datos por teclado, salida limpia (`break` adecuado).
- **Manejo de Errores (5 pts):** Prevención de caídas de software mediante excepciones.
- **Estilo y Comentarios (5 pts):** Código legible (PEP8), variables con nombres descriptivos, uso de f-strings.

## 12. Recursos Adicionales
- Documentación oficial de Python: docs.python.org
- PyTutor: Herramienta para visualizar la ejecución de código Python paso a paso en memoria.
