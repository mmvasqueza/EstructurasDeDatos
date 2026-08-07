"""
Generador del Notebook Interactivo — Unidad 1: Python Fundamentos
Ejecuta este script para crear el archivo .ipynb
"""
import json

cells = [
    # === CELDA 0: Título ===
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "# 🐍 Unidad 1: Rasgos Generales de Python\n",
            "## Notebook Interactivo — Programación con Estructuras de Datos\n",
            "\n",
            "> **Instrucciones:** Ejecuta cada celda en orden (Shift + Enter). Las celdas de verificación\n",
            "> te dirán si tu respuesta es correcta ✅ o incorrecta ❌.\n",
            "\n",
            "---"
        ]
    },
    # === CELDA 1: Variables y Tipos ===
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 📌 Sección 1: Variables y Tipos de Datos\n",
            "\n",
            "Python es un lenguaje **dinámicamente tipado**, lo que significa que no necesitas\n",
            "declarar el tipo de una variable. Python lo infiere automáticamente.\n",
            "\n",
            "```\n",
            "┌─────────────┬────────────────┬──────────────────┐\n",
            "│    Tipo     │    Ejemplo     │   type()         │\n",
            "├─────────────┼────────────────┼──────────────────┤\n",
            "│   int       │   42           │   <class 'int'>  │\n",
            "│   float     │   3.14         │ <class 'float'>  │\n",
            "│   str       │   'hola'       │   <class 'str'>  │\n",
            "│   bool      │   True/False   │  <class 'bool'>  │\n",
            "│   NoneType  │   None         │  <class 'None'>  │\n",
            "└─────────────┴────────────────┴──────────────────┘\n",
            "```"
        ]
    },
    # === CELDA 2: Ejemplo de Variables ===
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "# Ejemplo: Variables y tipos de datos\n",
            "nombre = 'Ana García'          # str\n",
            "edad = 20                      # int\n",
            "promedio = 8.75                # float\n",
            "es_activo = True               # bool\n",
            "telefono = None                # NoneType (valor desconocido)\n",
            "\n",
            "print(f'Nombre:   {nombre}  → tipo: {type(nombre).__name__}')\n",
            "print(f'Edad:     {edad}      → tipo: {type(edad).__name__}')\n",
            "print(f'Promedio: {promedio}  → tipo: {type(promedio).__name__}')\n",
            "print(f'Activo:   {es_activo}    → tipo: {type(es_activo).__name__}')\n",
            "print(f'Teléfono: {telefono}   → tipo: {type(telefono).__name__}')"
        ]
    },
    # === CELDA 3: Ejercicio 1 ===
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "### 🏋️ Ejercicio 1 — Variables\n",
            "Crea las siguientes variables:\n",
            "- `matricula` con tu número de carné (entero)\n",
            "- `carrera` con el nombre de tu carrera (cadena)\n",
            "- `creditos` con tus créditos acumulados (flotante)\n",
            "- `graduado` indicando si ya te graduaste (booleano)"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "# ✍️ TU CÓDIGO AQUÍ\n",
            "matricula = None      # Reemplaza None con tu valor\n",
            "carrera = None\n",
            "creditos = None\n",
            "graduado = None\n",
            "\n",
            "# ✅ Verificación automática\n",
            "try:\n",
            "    assert isinstance(matricula, int), '❌ matricula debe ser un entero'\n",
            "    assert isinstance(carrera, str), '❌ carrera debe ser una cadena de texto'\n",
            "    assert isinstance(creditos, float), '❌ creditos debe ser un número flotante'\n",
            "    assert isinstance(graduado, bool), '❌ graduado debe ser True o False'\n",
            "    print('✅ ¡Excelente! Todas las variables tienen el tipo correcto.')\n",
            "    print(f'   Matrícula: {matricula} | Carrera: {carrera}')\n",
            "    print(f'   Créditos: {creditos} | Graduado: {graduado}')\n",
            "except AssertionError as e:\n",
            "    print(f'❌ Error: {e}')\n",
            "except TypeError:\n",
            "    print('❌ Aún tienes valores None. Asigna valores reales a las variables.')"
        ]
    },
    # === CELDA 4: Operadores ===
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 📌 Sección 2: Operadores\n",
            "\n",
            "| Categoría | Operadores | Ejemplo |\n",
            "|-----------|------------|--------|\n",
            "| Aritméticos | `+ - * / // % **` | `10 // 3` → `3` |\n",
            "| Comparación | `== != > < >= <=` | `5 > 3` → `True` |\n",
            "| Lógicos | `and or not` | `True and False` → `False` |"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "# Demostración de operadores\n",
            "a, b = 17, 5\n",
            "\n",
            "print('=== Operadores Aritméticos ===')\n",
            "print(f'{a} + {b}  = {a + b}')    # Suma\n",
            "print(f'{a} - {b}  = {a - b}')    # Resta\n",
            "print(f'{a} * {b}  = {a * b}')    # Multiplicación\n",
            "print(f'{a} / {b}  = {a / b}')    # División real\n",
            "print(f'{a} // {b} = {a // b}')   # División entera\n",
            "print(f'{a} % {b}  = {a % b}')    # Módulo (residuo)\n",
            "print(f'{a} ** {b} = {a ** b}')   # Potencia\n",
            "\n",
            "print('\\n=== Operadores de Comparación ===')\n",
            "print(f'{a} == {b}: {a == b}')\n",
            "print(f'{a} != {b}: {a != b}')\n",
            "print(f'{a} > {b}: {a > b}')\n",
            "\n",
            "print('\\n=== Operadores Lógicos ===')\n",
            "x, y = True, False\n",
            "print(f'{x} and {y} = {x and y}')\n",
            "print(f'{x} or  {y} = {x or y}')\n",
            "print(f'not {x}     = {not x}')"
        ]
    },
    # === CELDA 5: Ejercicio 2 — Operadores ===
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "### 🏋️ Ejercicio 2 — Calculadora de Promedio\n",
            "Calcula el promedio de 5 notas y determina si el estudiante aprobó (promedio >= 6.0).\n",
            "Usa f-strings para mostrar el resultado con 2 decimales."
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "# ✍️ TU CÓDIGO AQUÍ\n",
            "nota1 = 8.5\n",
            "nota2 = 7.0\n",
            "nota3 = 5.5\n",
            "nota4 = 9.0\n",
            "nota5 = 6.5\n",
            "\n",
            "promedio = None  # Calcula el promedio de las 5 notas\n",
            "aprobado = None  # True si promedio >= 6.0, False si no\n",
            "\n",
            "# ✅ Verificación\n",
            "try:\n",
            "    assert promedio is not None, '❌ Calcula el promedio'\n",
            "    assert abs(promedio - 7.3) < 0.01, f'❌ El promedio calculado ({promedio}) no es correcto. Debería ser 7.3'\n",
            "    assert aprobado == True, '❌ El estado de aprobación no es correcto'\n",
            "    print(f'✅ Promedio: {promedio:.2f} — Estado: {\"Aprobado ✅\" if aprobado else \"Reprobado ❌\"}')\n",
            "except AssertionError as e:\n",
            "    print(str(e))"
        ]
    },
    # === CELDA 6: Condicionales ===
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 📌 Sección 3: Condicionales\n",
            "\n",
            "```python\n",
            "if condicion1:\n",
            "    # bloque 1\n",
            "elif condicion2:\n",
            "    # bloque 2  \n",
            "else:\n",
            "    # bloque por defecto\n",
            "```\n",
            "> 💡 En Python, la **indentación** (4 espacios) define los bloques de código."
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "# Ejemplo: Clasificador de notas\n",
            "def clasificar_nota(nota: float) -> str:\n",
            "    \"\"\"Clasifica una nota en letras A-F.\"\"\"\n",
            "    if nota >= 9.0:\n",
            "        return 'A — Excelente'\n",
            "    elif nota >= 8.0:\n",
            "        return 'B — Muy Bueno'\n",
            "    elif nota >= 7.0:\n",
            "        return 'C — Bueno'\n",
            "    elif nota >= 6.0:\n",
            "        return 'D — Suficiente'\n",
            "    else:\n",
            "        return 'F — Reprobado'\n",
            "\n",
            "# Prueba con diferentes notas\n",
            "notas_prueba = [9.5, 8.2, 7.1, 6.0, 4.5]\n",
            "for nota in notas_prueba:\n",
            "    print(f'Nota {nota:.1f} → {clasificar_nota(nota)}')"
        ]
    },
    # === CELDA 7: Ciclos ===
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 📌 Sección 4: Ciclos\n",
            "\n",
            "```\n",
            "FOR — Cuando sabes cuántas veces iterar:\n",
            "┌─────────────────────────────┐\n",
            "│ for elemento in coleccion:  │\n",
            "│     hacer_algo(elemento)    │\n",
            "└─────────────────────────────┘\n",
            "\n",
            "WHILE — Cuando iteras hasta que se cumpla una condición:\n",
            "┌─────────────────────────────┐\n",
            "│ while condicion:            │\n",
            "│     hacer_algo()            │\n",
            "│     actualizar_condicion()  │\n",
            "└─────────────────────────────┘\n",
            "```"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "# Ejemplo: Tabla de multiplicar con for\n",
            "numero = 7\n",
            "print(f'=== Tabla del {numero} ===')\n",
            "for i in range(1, 11):  # range(inicio, fin_exclusivo)\n",
            "    resultado = numero * i\n",
            "    print(f'{numero} × {i:2d} = {resultado:3d}')"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "# Ejemplo: Búsqueda con while\n",
            "numeros = [14, 7, 23, 5, 42, 11, 36]\n",
            "objetivo = 42\n",
            "indice = 0\n",
            "encontrado = False\n",
            "\n",
            "while indice < len(numeros) and not encontrado:\n",
            "    if numeros[indice] == objetivo:\n",
            "        encontrado = True\n",
            "    else:\n",
            "        indice += 1\n",
            "\n",
            "if encontrado:\n",
            "    print(f'✅ {objetivo} encontrado en la posición {indice}')\n",
            "else:\n",
            "    print(f'❌ {objetivo} no está en la lista')"
        ]
    },
    # === CELDA 8: Ejercicio 3 — FizzBuzz ===
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "### 🏋️ Ejercicio 3 — FizzBuzz Clásico\n",
            "Imprime los números del 1 al 30:\n",
            "- Si es divisible por 3, imprime `Fizz`\n",
            "- Si es divisible por 5, imprime `Buzz`  \n",
            "- Si es divisible por 3 Y 5, imprime `FizzBuzz`\n",
            "- De lo contrario, imprime el número\n",
            "\n",
            "*Pista: usa el operador módulo `%` para verificar divisibilidad*"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "# ✍️ TU CÓDIGO AQUÍ\n",
            "resultados = []  # Guarda cada resultado en esta lista\n",
            "\n",
            "for i in range(1, 31):\n",
            "    pass  # Reemplaza 'pass' con tu lógica\n",
            "\n",
            "# ✅ Verificación\n",
            "esperado = []\n",
            "for i in range(1, 31):\n",
            "    if i % 15 == 0: esperado.append('FizzBuzz')\n",
            "    elif i % 3 == 0: esperado.append('Fizz')\n",
            "    elif i % 5 == 0: esperado.append('Buzz')\n",
            "    else: esperado.append(str(i))\n",
            "\n",
            "if resultados == esperado:\n",
            "    print('✅ ¡FizzBuzz correcto!')\n",
            "    print(' | '.join(resultados))\n",
            "else:\n",
            "    print('❌ Resultado incorrecto. Revisa tu lógica.')\n",
            "    if resultados:\n",
            "        print(f'   Tu resultado: {resultados[:5]}...')\n",
            "    print(f'   Esperado:     {esperado[:5]}...')"
        ]
    },
    # === CELDA 9: Clases y OOP ===
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 📌 Sección 5: Clases y Programación Orientada a Objetos\n",
            "\n",
            "**Analogía:** Una clase es como un **plano de construcción** de una casa.\n",
            "Los objetos son las casas construidas a partir de ese plano.\n",
            "\n",
            "```\n",
            "CLASE (Molde/Plano)          OBJETO (Instancia)\n",
            "┌─────────────────┐          ┌─────────────────┐\n",
            "│  class Perro:   │  ──►     │ mi_perro = Perro │\n",
            "│  - nombre       │          │ nombre = 'Fido'  │\n",
            "│  - raza         │          │ raza = 'Labrador'│\n",
            "│  - ladrar()     │          │ ladrar()         │\n",
            "└─────────────────┘          └─────────────────┘\n",
            "```"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "# Ejemplo: Clase Estudiante\n",
            "class Estudiante:\n",
            "    \"\"\"Representa a un estudiante universitario.\"\"\"\n",
            "    \n",
            "    # Atributo de clase (compartido por todos los objetos)\n",
            "    universidad = 'Universidad Nacional'\n",
            "    \n",
            "    def __init__(self, nombre: str, matricula: int, carrera: str):\n",
            "        \"\"\"Constructor: inicializa los atributos del estudiante.\"\"\"\n",
            "        # Atributos de instancia (únicos por objeto)\n",
            "        self.nombre = nombre\n",
            "        self.matricula = matricula\n",
            "        self.carrera = carrera\n",
            "        self.notas = []       # Lista vacía de notas\n",
            "        self.activo = True\n",
            "    \n",
            "    def agregar_nota(self, nota: float) -> None:\n",
            "        \"\"\"Agrega una nota al estudiante.\"\"\"\n",
            "        if 0.0 <= nota <= 10.0:\n",
            "            self.notas.append(nota)\n",
            "        else:\n",
            "            print(f'❌ Nota {nota} inválida. Debe estar entre 0 y 10.')\n",
            "    \n",
            "    def calcular_promedio(self) -> float:\n",
            "        \"\"\"Calcula el promedio de las notas.\"\"\"\n",
            "        if not self.notas:\n",
            "            return 0.0\n",
            "        return sum(self.notas) / len(self.notas)\n",
            "    \n",
            "    def esta_aprobado(self) -> bool:\n",
            "        \"\"\"Retorna True si el promedio es >= 6.0.\"\"\"\n",
            "        return self.calcular_promedio() >= 6.0\n",
            "    \n",
            "    def __str__(self) -> str:\n",
            "        \"\"\"Representación legible del objeto.\"\"\"\n",
            "        estado = '✅ Aprobado' if self.esta_aprobado() else '❌ Reprobado'\n",
            "        return (f'Estudiante: {self.nombre} ({self.matricula})\\n'\n",
            "                f'Carrera: {self.carrera}\\n'\n",
            "                f'Promedio: {self.calcular_promedio():.2f} — {estado}')\n",
            "\n",
            "\n",
            "# Creando objetos (instancias)\n",
            "est1 = Estudiante('Carlos López', 2024001, 'Ing. en Sistemas')\n",
            "est2 = Estudiante('María Pérez', 2024002, 'Ing. en Sistemas')\n",
            "\n",
            "# Agregando notas\n",
            "for nota in [8.5, 7.0, 9.0, 6.5, 8.0]:\n",
            "    est1.agregar_nota(nota)\n",
            "\n",
            "for nota in [5.0, 4.5, 6.0, 5.5, 5.0]:\n",
            "    est2.agregar_nota(nota)\n",
            "\n",
            "print(est1)\n",
            "print('\\n' + '─' * 40 + '\\n')\n",
            "print(est2)"
        ]
    },
    # === CELDA 10: Ejercicio Final ===
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "### 🏋️ Ejercicio Final — Clase Producto\n",
            "Implementa una clase `Producto` con:\n",
            "- Atributos: `nombre` (str), `precio` (float), `stock` (int)\n",
            "- Método `vender(cantidad)`: reduce el stock. Si no hay suficiente, muestra error.\n",
            "- Método `reabastecer(cantidad)`: aumenta el stock.\n",
            "- Método `__str__`: muestra la información del producto.\n",
            "- Propiedad `disponible`: retorna True si stock > 0."
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "# ✍️ TU CÓDIGO AQUÍ\n",
            "class Producto:\n",
            "    def __init__(self, nombre: str, precio: float, stock: int):\n",
            "        pass  # Implementa el constructor\n",
            "    \n",
            "    def vender(self, cantidad: int) -> bool:\n",
            "        pass  # Retorna True si la venta fue exitosa\n",
            "    \n",
            "    def reabastecer(self, cantidad: int) -> None:\n",
            "        pass\n",
            "    \n",
            "    @property\n",
            "    def disponible(self) -> bool:\n",
            "        pass\n",
            "    \n",
            "    def __str__(self) -> str:\n",
            "        pass\n",
            "\n",
            "\n",
            "# ✅ Verificación automática\n",
            "try:\n",
            "    p = Producto('Laptop', 899.99, 10)\n",
            "    assert p.nombre == 'Laptop', '❌ Atributo nombre incorrecto'\n",
            "    assert p.precio == 899.99, '❌ Atributo precio incorrecto'\n",
            "    assert p.stock == 10, '❌ Atributo stock incorrecto'\n",
            "    assert p.disponible == True, '❌ disponible debe ser True con stock > 0'\n",
            "    \n",
            "    resultado = p.vender(3)\n",
            "    assert p.stock == 7, f'❌ Después de vender 3, stock debe ser 7. Tienes: {p.stock}'\n",
            "    \n",
            "    resultado_fallido = p.vender(100)\n",
            "    assert resultado_fallido == False, '❌ vender() debe retornar False si no hay stock suficiente'\n",
            "    assert p.stock == 7, '❌ El stock no debe cambiar si la venta falla'\n",
            "    \n",
            "    p.reabastecer(5)\n",
            "    assert p.stock == 12, f'❌ Después de reabastecer 5, stock debe ser 12. Tienes: {p.stock}'\n",
            "    \n",
            "    print('✅ ¡Clase Producto implementada correctamente!')\n",
            "    print(p)\n",
            "except AssertionError as e:\n",
            "    print(str(e))\n",
            "except AttributeError as e:\n",
            "    print(f'❌ Atributo o método faltante: {e}')\n",
            "except Exception as e:\n",
            "    print(f'❌ Error: {type(e).__name__}: {e}')"
        ]
    },
    # === CELDA 11: Resumen ===
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "---\n",
            "## 🎯 Resumen de la Unidad 1\n",
            "\n",
            "| Concepto | Lo que aprendiste |\n",
            "|----------|------------------|\n",
            "| Variables | Contenedores de datos tipados dinámicamente |\n",
            "| Tipos | int, float, str, bool, None |\n",
            "| Operadores | Aritméticos, comparación, lógicos |\n",
            "| Condicionales | if / elif / else |\n",
            "| Ciclos | for (colecciones), while (condiciones) |\n",
            "| Funciones | def, parámetros, return |\n",
            "| OOP | class, __init__, self, métodos |\n",
            "\n",
            "### 🚀 Siguiente Unidad: Complejidad Algorítmica (Big-O)\n",
            "Aprenderás a medir la eficiencia de tus algoritmos y entender por qué algunas\n",
            "soluciones son mejores que otras.\n",
            "\n",
            "---\n",
            "*Notebook creado para el curso Programación con Estructuras de Datos — 2° año Ing. Sistemas*"
        ]
    }
]

# Crear el notebook en formato .ipynb
notebook = {
    "nbformat": 4,
    "nbformat_minor": 5,
    "metadata": {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3"
        },
        "language_info": {
            "name": "python",
            "version": "3.10.0"
        }
    },
    "cells": cells
}

# Guardar el notebook
output_path = 'nb_U1_python_fundamentos.ipynb'
with open(output_path, 'w', encoding='utf-8') as f:
    json.dump(notebook, f, ensure_ascii=False, indent=2)

print(f'✅ Notebook generado: {output_path}')
print(f'   Celdas creadas: {len(cells)}')
print('   Ejecuta: jupyter notebook nb_U1_python_fundamentos.ipynb')
