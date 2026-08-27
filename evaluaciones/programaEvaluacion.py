
import json
import os

# Directorio de salida
OUTPUT_DIR = "ejercicios_colab"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Dominios temáticos para construir 100 variantes únicas de POO
DOMINIOS = [
    ("Banca", "CuentaBancaria", "saldo", "transacciones"),
    ("Logística", "PaqueteEnvio", "peso", "historial_rutas"),
    ("Ecommerce", "CarritoCompras", "total", "productos"),
    ("Videojuegos", "PersonajeJuego", "vida", "inventario"),
    ("Salud", "RegistroPaciente", "peso", "lecturas_presion"),
    ("Educacion", "EstudianteCurso", "promedio", "calificaciones"),
    ("Energia", "MedidorConsumo", "kwh", "lecturas_diarias"),
    ("Mascotas", "MascotaClinica", "edad", "historial_vacunas"),
    ("Streaming", "PerfilUsuario", "minutos", "lista_reproduccion"),
    ("Transporte", "VehiculoAutonomo", "bateria", "registro_viajes")
]

def generar_cuaderno(id_ejercicio, dominio, clase, attr_num, attr_lista):
    titulo = f"Ejercicio {id_ejercicio:03d} - Sistema de {dominio}"
    
    enunciado = f"""# {titulo}
    
## Instrucciones
Implementa la clase `{clase}` respetando los siguientes requerimientos:

1. **`__init__(self, nombre: str, {attr_num}: float)`**:
   - Inicializa las variables de instancia: `nombre` (str), `{attr_num}` (float), `{attr_lista}` (list vacía) y `activo` (bool = True).

2. **`evaluar_condicion(self, limite: float, factor: float) -> float`**:
   - Usa operadores aritméticos, lógicos y condicionales (`if / elif / else`).
   - Si `{attr_num}` >= limite y `activo` es True: retorna `{attr_num}` * factor.
   - Elif `{attr_num}` < limite y `{attr_num}` > 0: retorna `{attr_num}` + 10.0.
   - Else: retorna 0.0.

3. **`procesar_registros(self, datos: list) -> float`**:
   - Usa un ciclo `for` para recorrer `datos` (lista de floats/ints/None).
   - Ignora los elementos que sean `None`.
   - Acumula los valores válidos en `{attr_num}` y agrega cada valor a `{attr_lista}`.
   - Si `{attr_num}` supera los 500.0, desactiva la entidad (`activo = False`).
   - Retorna el valor final de `{attr_num}`.

4. **`acumular_hasta_objetivo(self, objetivo: float, paso: float) -> int`**:
   - Usa un ciclo `while` para incrementar `{attr_num}` en `paso` mientras `{attr_num}` sea estrictamente menor que `objetivo`.
   - Retorna la cantidad de iteraciones/pasos realizados.
"""

    codigo_alumno = f"""# Escribe tu solución aquí
class {clase}:
    def __init__(self, nombre: str, {attr_num}: float):
        pass

    def evaluar_condicion(self, limite: float, factor: float) -> float:
        pass

    def procesar_registros(self, datos: list) -> float:
        pass

    def acumular_hasta_objetivo(self, objetivo: float, paso: float) -> int:
        pass
"""

    test_evaluador = f"""# ==============================================================================
# MOTOR DE AUTOEVALUACIÓN (NO MODIFICAR ESTA CELDA)
# ==============================================================================
import unittest

class TestEjercicio(unittest.TestCase):
    def test_01_init_y_atributos(self):
        obj = {clase}("Test", 50.0)
        self.assertTrue(hasattr(obj, 'nombre'), "Falta el atributo 'nombre'.")
        self.assertTrue(hasattr(obj, '{attr_num}'), "Falta el atributo '{attr_num}'.")
        self.assertTrue(hasattr(obj, '{attr_lista}'), "Falta el atributo '{attr_lista}'.")
        self.assertTrue(hasattr(obj, 'activo'), "Falta el atributo 'activo'.")
        self.assertEqual(getattr(obj, 'activo'), True, "El atributo 'activo' debe ser True por defecto.")

    def test_02_evaluar_condicion(self):
        obj = {clase}("Test", 100.0)
        res1 = obj.evaluar_condicion(50.0, 1.5)
        self.assertEqual(res1, 150.0, "Fallo en la lógica del condicional/multiplicación.")
        
        obj2 = {clase}("Test2", 20.0)
        res2 = obj2.evaluar_condicion(50.0, 1.5)
        self.assertEqual(res2, 30.0, "Fallo en la rama elif de evaluar_condicion.")

    def test_03_ciclo_for_y_colecciones(self):
        obj = {clase}("Test", 10.0)
        res = obj.procesar_registros([5.0, None, 15.0, 20.0])
        self.assertEqual(res, 50.0, "Fallo en acumulación del ciclo for o filtrado de None.")
        self.assertEqual(len(getattr(obj, '{attr_lista}')), 3, "No se ignoraron correctamente los valores None.")

    def test_04_ciclo_while(self):
        obj = {clase}("Test", 10.0)
        pasos = obj.acumular_hasta_objetivo(30.0, 5.0)
        self.assertEqual(pasos, 4, "Fallo en la cantidad de iteraciones del ciclo while.")
        self.assertEqual(getattr(obj, '{attr_num}'), 30.0, "Fallo en el incremento dentro del ciclo while.")

suite = unittest.TestLoader().loadTestsFromTestCase(TestEjercicio)
runner = unittest.TextTestRunner(verbosity=0)
res = runner.run(suite)

total = res.testsRun
errores = len(res.failures) + len(res.errors)
nota = round(((total - errores) / total) * 10, 1)

print("\\n" + "="*45)
print(f" RESULTADO FINAL DE EVALUACIÓN")
print("="*45)
print(f" NOTA OBTENIDA: {{nota}} / 10.0\\n")

if errores > 0:
    print("DETALLE DE DETECCIONES DE ERROR:")
    for f in res.failures:
        print(f" ❌ {{f[1]}}")
    for e in res.errors:
        print(f" ⚠️ Error de ejecución: {{e[1]}}")
else:
    print(" 🎉 ¡Excelente! Lógica de POO, ciclos y condicionales correcta.")
"""

    notebook = {
        "cells": [
            {"cell_type": "markdown", "metadata": {}, "source": [enunciado]},
            {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [codigo_alumno]},
            {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [test_evaluador]}
        ],
        "metadata": {"language_info": {"name": "python"}},
        "nbformat": 4,
        "nbformat_minor": 0
    }
    return notebook

# Generación masiva
manifiesto = []
ejercicio_id = 1

for i in range(10):
    for d in DOMINIOS:
        dominio, clase, attr_num, attr_lista = d
        clase_var = f"{clase}V{i+1}"
        nb = generar_cuaderno(ejercicio_id, dominio, clase_var, attr_num, attr_lista)
        
        filename = f"ejercicio_{ejercicio_id:03d}.ipynb"
        filepath = os.path.join(OUTPUT_DIR, filename)
        
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(nb, f, ensure_ascii=False, indent=2)
            
        manifiesto.append({
            "id": ejercicio_id,
            "archivo": filename,
            "titulo": f"Ejercicio {ejercicio_id:03d} - {dominio}"
        })
        ejercicio_id += 1

with open("lista_ejercicios.json", "w", encoding="utf-8") as f:
    json.dump(manifiesto, f, ensure_ascii=False, indent=2)

print(f"✅ Se han generado {ejercicio_id - 1} cuadernos en '{OUTPUT_DIR}/' y el manifiesto 'lista_ejercicios.json'.")