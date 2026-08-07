# Proyecto Final Integrador (Semanas 15-16)

## Descripción General
El proyecto final tiene como objetivo aplicar, de manera integrada, los conocimientos adquiridos a lo largo del curso. Los estudiantes desarrollarán una aplicación funcional orientada a objetos en Python que incorpore al menos tres (3) estructuras de datos diferentes vistas en clase.

## Opciones de Proyecto
*Elige UNA de las siguientes opciones.*

### Opción A: Sistema de Gestión de Red Hospitalaria
Desarrolla un sistema de despacho y triaje:
- **Grafo:** Mapa de hospitales, estaciones de ambulancia y puntos de emergencia (aristas ponderadas por distancia).
- **Cola de Prioridad (Priority Queue):** Gestión de pacientes en espera según la urgencia (triaje).
- **Árbol Binario (BST):** Directorio de especialidades médicas.
- **Tabla Hash (Dict):** Registro rápido de historial médico de pacientes (DNI como clave).

### Opción B: Motor de Búsqueda Simplificado
Simula el indexado y búsqueda de documentos de texto local:
- **Árbol Binario de Búsqueda (BST):** Almacenar las palabras clave encontradas en los documentos.
- **Tabla Hash:** Mapeo directo entre la ruta del documento y sus metadatos.
- **Grafo:** Referencias (links) entre distintos documentos (PageRank básico).
- **Pila (Stack):** Historial de las últimas búsquedas (para función 'Deshacer').

### Opción C: Sistema de Redes Sociales
Simula el backend de una red social como Twitter o Instagram:
- **Grafo:** Relaciones sociales (seguidores y seguidos).
- **Cola:** Generación del 'feed' de noticias (posts recientes a mostrar).
- **Árbol (BST / AVL):** Categorías o hashtags para agrupar contenido.
- **Tabla Hash:** Almacenamiento rápido de perfiles de usuario.

## Requisitos Técnicos
- **Lenguaje:** Python 3.10+
- **Paradigma:** Orientado a Objetos (Clases, herencia, encapsulamiento).
- **Sin Librerías Externas de ED:** No se puede usar `networkx`, debes programar tus propias clases de ED.

## Entregables
1. Código fuente (`.py` o `.ipynb`).
2. Archivo `README.md` con instrucciones de ejecución y descripción arquitectónica.
3. Presentación / Demo en vivo de 5 minutos mostrando la funcionalidad principal.

## Rúbrica de Evaluación (100 Puntos)
- **Funcionalidad (40 pts):** El sistema hace lo solicitado sin errores de ejecución (crashes).
- **Calidad del Código OOP (20 pts):** Diseño lógico de clases, encapsulamiento, nombres descriptivos (PEP8).
- **Análisis de Complejidad Big-O (20 pts):** Documentación que explique la complejidad temporal de las 3 operaciones más importantes del sistema.
- **Presentación y Documentación (20 pts):** README claro y defensa del código en la presentación.

## Cronograma
- **Semana 14 (Fin de semana):** Selección de tema y conformación de equipos (máximo 2 personas).
- **Semana 15 (Clase 2):** Revisión de progreso (Diagrama de clases y estructuras base).
- **Semana 16:** Presentaciones finales y entrega del repositorio.
