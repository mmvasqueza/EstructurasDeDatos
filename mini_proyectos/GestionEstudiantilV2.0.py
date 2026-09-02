"""
================================================================================
SISTEMA DE GESTION DE NOTAS ESCOLARES CON CRUD Y PERSISTENCIA JSON (CLOUD READY)
================================================================================

CONCEPTOS APLICADOS:
    - Clases, Objetos, Encapsulamiento, Herencia y Polimorfismo (POO)
    - CRUD Completo (Crear, Leer, Actualizar, Eliminar)
    - Persistencia de datos mediante archivos JSON (Compatible con Google Drive)
================================================================================
"""

import json
import os

# ==============================================================================
# 1. CONSTANTES GLOBALES Y CONFIGURACIÓN DE PERSISTENCIA
# ==============================================================================
NOTA_MINIMA_APROBACION = 3.00
NOTA_MAXIMA = 5.00
NOTA_MINIMA = 0.0
CANTIDAD_NOTAS = 6

# Nombre del archivo JSON (si está sincronizado con Google Drive para Escritorio,
# se actualizará automáticamente en la nube y estará disponible para otros usuarios).
ARCHIVO_DATOS = "mini_proyectos/estudiantes.json"


# ==============================================================================
# 2. FUNCIONES AUXILIARES
# ==============================================================================

def mostrar_linea():
    print("=" * 60)


def mostrar_titulo(titulo):
    mostrar_linea()
    print(f"  {titulo}")
    mostrar_linea()


def pausar():
    input("\n  Presione ENTER para continuar...")


# ==============================================================================
# 3. FUNCIONES DE VALIDACIÓN Y CÁLCULO
# ==============================================================================

def leer_texto(mensaje):
    while True:
        texto = input(f"  {mensaje}").strip()
        if texto:
            return texto
        print("    ⚠ El campo no puede estar vacío.")


def leer_numero(mensaje, minimo, maximo):
    while True:
        try:
            valor = float(input(f"  {mensaje}"))
            if minimo <= valor <= maximo:
                return valor
            print(f"    ⚠ Debe estar entre {minimo} y {maximo}.")
        except ValueError:
            print("    ⚠ Ingrese un número válido.")


def calcular_promedio(notas):
    if len(notas) == 0:
        return 0.0
    return sum(notas) / len(notas)


def determinar_estado(promedio):
    return "APROBADO" if promedio >= NOTA_MINIMA_APROBACION else "REPROBADO"


def determinar_mencion(promedio):
    if promedio >= 4.70:
        return "Excelencia"
    elif promedio >= 4.30:
        return "Sobresaliente"
    elif promedio >= 3.90:
        return "Distinguido"
    elif promedio >= 3.30:
        return "Bueno"
    elif promedio >= NOTA_MINIMA_APROBACION:
        return "Aprobado"
    elif promedio >= 3.0:
        return "En recuperación"
    else:
        return "Reprobado"


def clasificar_rendimiento(promedio):
    if promedio >= 4.30 and promedio <= NOTA_MAXIMA:
        return "ALTO"
    elif promedio >= 3.30 and promedio < 4.29:
        return "MEDIO"
    elif promedio >= NOTA_MINIMA_APROBACION and promedio < 3.29:
        return "BAJO"
    else:
        return "CRITICO"


# ==============================================================================
# 4. CLASE BASE: Estudiante (POO - Encapsulamiento)
# ==============================================================================

class Estudiante:
    """Clase que representa a un estudiante con sus notas aplicando Encapsulamiento."""

    _contador_estudiantes = 0

    def __init__(self, nombre, edad, grado, id_personalizado=None):
        if id_personalizado:
            self._id = id_personalizado
            if id_personalizado >= Estudiante._contador_estudiantes:
                Estudiante._contador_estudiantes = id_personalizado
        else:
            Estudiante._contador_estudiantes += 1
            self._id = Estudiante._contador_estudiantes

        self._nombre = nombre
        self._edad = edad
        self._grado = grado
        self._notas = []
        self._promedio = 0.0
        self._estado = ""
        self._mencion = ""
        self._rendimiento = ""

    # ========== GETTERS ==========
    @property
    def id(self):
        return self._id

    @property
    def nombre(self):
        return self._nombre

    @property
    def edad(self):
        return self._edad

    @property
    def grado(self):
        return self._grado

    @property
    def notas(self):
        return self._notas.copy()

    @property
    def promedio(self):
        return self._promedio

    @property
    def estado(self):
        return self._estado

    @property
    def mencion(self):
        return self._mencion

    @property
    def rendimiento(self):
        return self._rendimiento

    # ========== SETTERS ==========
    @nombre.setter
    def nombre(self, valor):
        if valor.strip():
            self._nombre = valor
        else:
            raise ValueError("El nombre no puede estar vacío.")

    @edad.setter
    def edad(self, valor):
        if valor > 0:
            self._edad = valor
        else:
            raise ValueError("La edad debe ser mayor a cero.")

    @grado.setter
    def grado(self, valor):
        if 1 <= valor <= 5:
            self._grado = valor
        else:
            raise ValueError("El grado debe estar entre 1 y 5.")

    # ========== MÉTODOS DE INSTANCIA ==========

    def agregar_nota(self, nota):
        if NOTA_MINIMA <= nota <= NOTA_MAXIMA:
            self._notas.append(nota)
        else:
            raise ValueError(f"Nota fuera de rango: {nota}")

    def limpiar_notas(self): 
        self._notas = []

    def calcular_resultados(self):
        self._promedio = calcular_promedio(self._notas)
        self._estado = determinar_estado(self._promedio)
        self._mencion = determinar_mencion(self._promedio)
        self._rendimiento = clasificar_rendimiento(self._promedio)

    def esta_aprobado(self):
        return self._estado == "APROBADO"

    def to_dict(self):
        """Convierte el objeto a Diccionario para serialización JSON."""
        return {
            "tipo": "regular",
            "id": self._id,
            "nombre": self._nombre,
            "edad": self._edad,
            "grado": self._grado,
            "notas": self._notas
        }

    @classmethod
    def from_dict(cls, data):
        """Crea un objeto Estudiante a partir de un diccionario JSON."""
        est = cls(data["nombre"], data["edad"], data["grado"], data["id"])
        est._notas = data.get("notas", [])
        est.calcular_resultados()
        return est

    def __str__(self):
        icono = "✅" if self.esta_aprobado() else "❌"
        return (f"{icono} [{self._id:03d}] {self._nombre:<20} "
                f"Edad: {self._edad:2d} | Grado: {self._grado} | "
                f"Prom: {self._promedio:5.1f} | {self._estado}")

    def __lt__(self, otro):
        if not isinstance(otro, Estudiante):
            return NotImplemented
        return self._promedio > otro._promedio


# ==============================================================================
# 5. HERENCIA: EstudianteBecado hereda de Estudiante
# ==============================================================================

class EstudianteBecado(Estudiante):
    """Clase hija que hereda de Estudiante para aplicar Polimorfismo y Herencia."""

    def __init__(self, nombre, edad, grado, porcentaje_beca, id_personalizado=None):
        super().__init__(nombre, edad, grado, id_personalizado)
        self._porcentaje_beca = porcentaje_beca
        self._tipo_beca = self._clasificar_beca()

    def _clasificar_beca(self):
        if self._porcentaje_beca >= 80:
            return "Beca Completa"
        elif self._porcentaje_beca >= 50:
            return "Beca Parcial Mayor"
        else:
            return "Beca Parcial Menor"

    @property
    def porcentaje_beca(self):
        return self._porcentaje_beca

    @porcentaje_beca.setter
    def porcentaje_beca(self, valor):
        if 0 <= valor <= 100:
            self._porcentaje_beca = valor
            self._tipo_beca = self._clasificar_beca()
        else:
            raise ValueError("El porcentaje de beca debe estar entre 0 y 100.")

    @property
    def tipo_beca(self):
        return self._tipo_beca

    # Polimorfismo en cálculo de resultados
    def calcular_resultados(self):
        super().calcular_resultados()
        if self.esta_aprobado():
            self._mencion = f"{self._mencion} (Becado)"

    def to_dict(self):
        d = super().to_dict()
        d["tipo"] = "becado"
        d["porcentaje_beca"] = self._porcentaje_beca
        return d

    @classmethod
    def from_dict(cls, data):
        est = cls(data["nombre"], data["edad"], data["grado"], data["porcentaje_beca"], data["id"])
        est._notas = data.get("notas", [])
        est.calcular_resultados()
        return est

    def __str__(self):
        base = super().__str__()
        return f"{base} | 🎓 {self._tipo_beca} ({self._porcentaje_beca}%)"


# ==============================================================================
# 6. GESTIÓN DE PERSISTENCIA (JSON / CLOUD SYNC)
# ==============================================================================

def guardar_datos(estudiantes):
    """Guarda la lista de estudiantes en el archivo JSON local (sincronizable con Drive)."""
    try:
        datos = [est.to_dict() for est in estudiantes]
        with open(ARCHIVO_DATOS, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=4, ensure_ascii=False)
    except Exception as e:
        print(f"\n  ❌ Error al guardar en el archivo JSON: {e}")


def cargar_datos():
    """Carga los estudiantes desde el archivo JSON (permite obtener cambios de otros usuarios en Drive)."""
    estudiantes = []
    if not os.path.exists(ARCHIVO_DATOS):
        return estudiantes

    try:
        with open(ARCHIVO_DATOS, "r", encoding="utf-8") as f:
            datos = json.load(f)
            for item in datos:
                if item.get("tipo") == "becado":
                    estudiantes.append(EstudianteBecado.from_dict(item))
                else:
                    estudiantes.append(Estudiante.from_dict(item))
    except Exception as e:
        print(f"\n  ⚠ Error al leer el archivo JSON: {e}. Se iniciará con lista vacía.")
    
    return estudiantes


# ==============================================================================
# 7. OPERACIONES CRUD (Crear, Leer, Actualizar, Eliminar)
# ==============================================================================

def crear_estudiante(estudiantes):
    """[C - CREATE] Registra un nuevo estudiante regular o becado."""
    mostrar_titulo("REGISTRAR NUEVO ESTUDIANTE (CREATE)")
    print("  [1] Estudiante Regular")
    print("  [2] Estudiante Becado")
    tipo_op = leer_numero("Seleccione tipo: ", 1, 2)

    nombre = leer_texto("Nombre completo: ")
    edad = int(leer_numero("Edad: ", 15, 70))
    grado = int(leer_numero("Grado (1-5): ", 1, 5))

    if tipo_op == 1:
        estudiante = Estudiante(nombre, edad, grado)
    else:
        porcentaje = leer_numero("Porcentaje de beca (0-100): ", 0, 100)
        estudiante = EstudianteBecado(nombre, edad, grado, porcentaje)

    print(f"\n  Ingrese las {CANTIDAD_NOTAS} notas del estudiante:")
    for i in range(1, CANTIDAD_NOTAS + 1):
        nota = leer_numero(f"  Nota {i}: ", NOTA_MINIMA, NOTA_MAXIMA)
        estudiante.agregar_nota(nota)

    estudiante.calcular_resultados()
    estudiantes.append(estudiante)
    guardar_datos(estudiantes)

    print(f"\n  ✅ Estudiante registrado y guardado exitosamente en la nube/disco.")
    print(f"     {estudiante}")
    pausar()


def leer_estudiantes(estudiantes):
    """[R - READ] Muestra la lista de todos los estudiantes."""
    mostrar_titulo("LISTA DE ESTUDIANTES (READ)")

    if not estudiantes:
        print("\n  No hay estudiantes registrados.")
        pausar()
        return

    print(f"\n  Total: {len(estudiantes)} estudiantes\n")
    for estudiante in estudiantes:
        print(f"  {estudiante}")

    pausar()


def actualizar_estudiante(estudiantes):
    """[U - UPDATE] Actualiza los datos o calificaciones de un estudiante existente."""
    mostrar_titulo("ACTUALIZAR ESTUDIANTE (UPDATE)")

    if not estudiantes:
        print("\n  No hay estudiantes registrados.")
        pausar()
        return

    for e in estudiantes:
        print(f"  ID: {e.id} | Nombre: {e.nombre}")

    id_buscar = int(leer_numero("Ingrese el ID del estudiante a actualizar: ", 1, 9999))
    
    estudiante_encontrado = None
    for est in estudiantes:
        if est.id == id_buscar:
            estudiante_encontrado = est
            break

    if not estudiante_encontrado:
        print(f"\n  ❌ No se encontró un estudiante con ID {id_buscar}.")
        pausar()
        return

    print(f"\n  Estudiante seleccionado: {estudiante_encontrado.nombre}")
    print("  [1] Modificar Datos Generales (Nombre, Edad, Grado)")
    print("  [2] Modificar Notas")
    if isinstance(estudiante_encontrado, EstudianteBecado):
        print("  [3] Modificar Porcentaje de Beca")
    
    op_act = int(leer_numero("Seleccione qué desea actualizar: ", 1, 3))

    if op_act == 1:
        nuevo_nombre = leer_texto(f"Nuevo nombre [{estudiante_encontrado.nombre}]: ")
        nueva_edad = int(leer_numero(f"Nueva edad [{estudiante_encontrado.edad}]: ", 15, 70))
        nuevo_grado = int(leer_numero(f"Nuevo grado [{estudiante_encontrado.grado}]: ", 1, 5))
        
        estudiante_encontrado.nombre = nuevo_nombre
        estudiante_encontrado.edad = nueva_edad
        estudiante_encontrado.grado = nuevo_grado
        print("\n  ✅ Datos generales actualizados con éxito.")

    elif op_act == 2:
        print(f"\n  Ingrese las nuevas {CANTIDAD_NOTAS} notas:")
        estudiante_encontrado.limpiar_notas()
        for i in range(1, CANTIDAD_NOTAS + 1):
            nota = leer_numero(f"  Nota {i}: ", NOTA_MINIMA, NOTA_MAXIMA)
            estudiante_encontrado.agregar_nota(nota)
        print("\n  ✅ Notas actualizadas con éxito.")

    elif op_act == 3 and isinstance(estudiante_encontrado, EstudianteBecado):
        nuevo_porcentaje = leer_numero(f"Nuevo porcentaje de beca [{curr := estudiante_encontrado.porcentaje_beca}]: ", 0, 100)
        estudiante_encontrado.porcentaje_beca = nuevo_porcentaje
        print("\n  ✅ Beca actualizada con éxito.")

    estudiante_encontrado.calcular_resultados()
    guardar_datos(estudiantes)
    pausar()


def eliminar_estudiante(estudiantes):
    """[D - DELETE] Elimina un estudiante del sistema y actualiza el archivo JSON."""
    mostrar_titulo("ELIMINAR ESTUDIANTE (DELETE)")

    if not estudiantes:
        print("\n  No hay estudiantes registrados.")
        pausar()
        return

    for e in estudiantes:
        print(f"  ID: {e.id} | Nombre: {e.nombre}")

    id_buscar = int(leer_numero("Ingrese el ID del estudiante a eliminar: ", 1, 9999))
    
    estudiante_a_eliminar = None
    for est in estudiantes:
        if est.id == id_buscar:
            estudiante_a_eliminar = est
            break

    if not estudiante_a_eliminar:
        print(f"\n  ❌ No se encontró un estudiante con ID {id_buscar}.")
        pausar()
        return

    confirmar = input(f"  ¿Está seguro de eliminar a '{estudiante_a_eliminar.nombre}'? (s/n): ").strip().lower()
    if confirmar == 's':
        estudiantes.remove(estudiante_a_eliminar)
        guardar_datos(estudiantes)
        print("\n  ✅ Estudiante eliminado exitosamente de la base de datos.")
    else:
        print("\n  Operación cancelada.")

    pausar()


# ==============================================================================
# 8. FUNCIONES ADICIONALES DE REPORTES Y CONSULTAS
# ==============================================================================

def reporte_completo(estudiantes):
    mostrar_titulo("REPORTE COMPLETO DEL CURSO")
    if not estudiantes:
        print("\n  No hay estudiantes registrados.")
        pausar()
        return

    ordenados = sorted(estudiantes)
    print(f"\n  {'ID':<4} {'Nombre':<22} {'Notas':<18} {'Prom':>6} {'Estado':<12} {'Mención':<18}")
    print("  " + "-" * 78)

    for posicion, est in enumerate(ordenados, 1):
        notas_str = ", ".join(f"{n:.0f}" for n in est.notas)
        icono = "🥇" if posicion == 1 else "🥈" if posicion == 2 else "🥉" if posicion == 3 else "  "
        print(f"  {icono}{est.id:<2} {est.nombre[:20]:<22} {notas_str:<18} "
              f"{est.promedio:>6.1f} {est.estado:<12} {est.mencion}")

    pausar()


def estadisticas_curso(estudiantes):
    mostrar_titulo("ESTADÍSTICAS DEL CURSO")
    if not estudiantes:
        print("\n  No hay datos suficientes.")
        pausar()
        return

    total = len(estudiantes)
    aprobados = sum(1 for e in estudiantes if e.esta_aprobado())
    reprobados = total - aprobados
    suma_promedios = sum(e.promedio for e in estudiantes)
    
    mejor_estudiante = max(estudiantes, key=lambda e: e.promedio)
    peor_estudiante = min(estudiantes, key=lambda e: e.promedio)

    promedio_curso = suma_promedios / total
    porcentaje_aprobacion = (aprobados / total) * 100

    print(f"\n  📊 ESTADÍSTICAS GENERALES:")
    print(f"     Total estudiantes: {total}")
    print(f"     Promedio del curso: {promedio_curso:.1f}")
    print(f"     Aprobados: {aprobados} ({porcentaje_aprobacion:.1f}%)")
    print(f"     Reprobados: {reprobados} ({100 - porcentaje_aprobacion:.1f}%)")

    print(f"\n  🏆 MEJOR ESTUDIANTE:")
    print(f"     {mejor_estudiante.nombre} - Promedio: {mejor_estudiante.promedio:.1f}")

    print(f"\n  ⚠ ESTUDIANTE CON MENOR PROMEDIO:")
    print(f"     {peor_estudiante.nombre} - Promedio: {peor_estudiante.promedio:.1f}")

    pausar()


def buscar_estudiante(estudiantes):
    mostrar_titulo("BUSCAR ESTUDIANTE")
    if not estudiantes:
        print("\n  No hay estudiantes registrados.")
        pausar()
        return

    busqueda = leer_texto("Ingrese nombre o parte del nombre: ").lower()
    encontrados = [e for e in estudiantes if busqueda in e.nombre.lower()]

    if encontrados:
        print(f"\n  ✅ Se encontraron {len(encontrados)} resultado(s):\n")
        for e in encontrados:
            print(f"     {e}")
            print(f"        Notas: {e.notas}")
            print(f"        Mención: {e.mencion}")
            print(f"        Rendimiento: {e.rendimiento}")
    else:
        print(f"\n  ❌ No se encontraron estudiantes con '{busqueda}'.")

    pausar()


def sincronizar_nube(estudiantes):
    """Refresca la lista cargando de nuevo el archivo JSON (simulando actualización desde Google Drive)."""
    mostrar_titulo("SINCRONIZAR CON GOOGLE DRIVE (CLOUD)")
    print("  Verificando cambios en el archivo compartido...")
    global alumnos_cargados
    alumnos_cargados = cargar_datos()
    print(f"\n  ✅ Sincronización exitosa. Estudiantes actuales cargados: {len(alumnos_cargados)}")
    pausar()
    return alumnos_cargados


# ==============================================================================
# 9. MENÚ PRINCIPAL E INTERFAZ
# ==============================================================================

def menu_principal():
    print("\n" + "=" * 60)
    print("  📚 SISTEMA DE GESTIÓN DE NOTAS (POO + CRUD + DRIVE JSON)")
    print("=" * 60)
    print("  [1] Crear / Registrar estudiante (Create)")
    print("  [2] Ver lista de estudiantes (Read)")
    print("  [3] Actualizar datos o notas de estudiante (Update)")
    print("  [4] Eliminar estudiante (Delete)")
    print("  [5] Reporte completo del curso")
    print("  [6] Estadísticas del curso")
    print("  [7] Buscar estudiante por nombre")
    print("  [8] Sincronizar datos (Recargar desde Drive/JSON)")
    print("  [0] Salir")
    print("=" * 60)

    while True:
        try:
            opcion = int(input("  Seleccione opción: "))
            if 0 <= opcion <= 8:
                return opcion
            print("    ⚠ Opción inválida.")
        except ValueError:
            print("    ⚠ Ingrese un número.")


def main():
    # Cargar datos automáticamente al iniciar desde el archivo JSON compartido
    estudiantes = cargar_datos()

    print("\n" + "=" * 60)
    print("  📚 BIENVENIDO AL SISTEMA DE NOTAS ESCOLARES EN LA NUBE")
    print("=" * 60)
    print(f"  Estado: {len(estudiantes)} registros cargados desde '{ARCHIVO_DATOS}'.")
    pausar()

    ejecutando = True
    while ejecutando:
        try:
            opcion = menu_principal()

            if opcion == 1:
                crear_estudiante(estudiantes)
            elif opcion == 2:
                leer_estudiantes(estudiantes)
            elif opcion == 3:
                actualizar_estudiante(estudiantes)
            elif opcion == 4:
                eliminar_estudiante(estudiantes)
            elif opcion == 5:
                reporte_completo(estudiantes)
            elif opcion == 6:
                estadisticas_curso(estudiantes)
            elif opcion == 7:
                buscar_estudiante(estudiantes)
            elif opcion == 8:
                estudiantes = sincronizar_nube(estudiantes)
            elif opcion == 0:
                ejecutando = False
                print("\n" + "=" * 60)
                print("  👋 Gracias por usar el sistema. ¡Cambios guardados y sincronizados!")
                print("=" * 60 + "\n")

        except KeyboardInterrupt:
            print("\n\n  Programa interrumpido.")
            ejecutando = False
        except Exception as e:
            print(f"\n  ❌ Error imprevisto: {e}")
            pausar()


if __name__ == "__main__":
    main()
