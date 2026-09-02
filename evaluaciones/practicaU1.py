import json

# Plantilla de estructura JSON para Jupyter/Colab
def crear_notebook(titulo, enunciado, codigo_base, pruebas_unitarias):
    notebook = {
        "cells": [
            {"cell_type": "markdown", "metadata": {}, "source": [f"# Ejercicio: {titulo}\n\n", enunciado]},
            {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [codigo_base]},
            {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [pruebas_unitarias]}
        ],
        "metadata": {"language_info": {"name": "python"}},
        "nbformat": 4,
        "nbformat_minor": 0
    }
    return notebook

# Ejemplo de loop para guardar los 100 archivos
# for i in range(1, 101):
#     nb = crear_notebook(f"Ejercicio_{i}", enunciado_i, codigo_i, test_i)
#     with open(f"ejercicio_{i}.ipynb", "w", encoding="utf-8") as f:
#         json.dump(nb, f, ensure_ascii=False, indent=2)