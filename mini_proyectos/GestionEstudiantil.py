
"""
================================================================================
SISTEMA DE GESTION DE NOTAS ESCOLARES BY MARCELO VASQUEZ
================================================================================

PROBLEMA REAL:
    Un profesor necesita administrar las calificaciones de sus estudiantes,
    calcular promedios, determinar quienes aprueban o reprueban, y generar
    un reporte final ordenado por rendimiento.

CONCEPTOS DE PROGRAMACIÓN QUE SERÁN APLICADOS EN ESTE PROGRAMA:
    - Variables y tipos de datos (str, int, float, bool, list, dict)
    - Entrada/salida de datos (input, print)
    - Operadores aritmeticos, relacionales y logicos
    - Estructuras condicionales (if, elif, else)
    - Estructuras repetitivas (for, while)
    - Funciones (def() con y sin parametros, con y sin retorno)
    - Listas ([]) y diccionarios ({})
    - Clases y objetos (POO)
    - Encapsulamiento, herencia, polimorfismo
    - Manejo de excepciones (try, except)
    - Modulos y funciones principales (__main__)
================================================================================
"""


# ==============================================================================
# 1. CONSTANTES GLOBALES
# ==============================================================================
NOTA_MINIMA_APROBACION = 3.00
NOTA_MAXIMA = 5.00
NOTA_MINIMA = 0.0
CANTIDAD_NOTAS = 6


# ==============================================================================
# 2. FUNCIONES AUXILIARES (sin retorno, sin parametros)
# ==============================================================================

def mostrar_linea():
    """Imprime una linea separadora. Funcion sin parametros ni retorno."""
    print("=" * 60)


def mostrar_titulo(titulo):
    """Imprime un titulo centrado. Funcion con parametro, sin retorno."""
    mostrar_linea()
    print(f"  {titulo}")
    mostrar_linea()


def pausar():
    """Pausa la ejecucion esperando ENTER."""
    input("\n  Presione ENTER para continuar...")


# ==============================================================================
# 3. FUNCIONES CON RETORNO (operaciones y validaciones)
# ==============================================================================

def leer_texto(mensaje):
    """Lee texto del usuario. Funcion con parametro y retorno."""
    while True:
        texto = input(f"  {mensaje}").strip()
        if texto:
            return texto
        print("    ⚠ El campo no puede estar vacio.")


def leer_numero(mensaje, minimo, maximo):
    """Lee un numero flotante validado en un rango."""
    while True:
        try:
            valor = float(input(f"  {mensaje}"))
            if minimo <= valor <= maximo:
                return valor
            print(f"    ⚠ Debe estar entre {minimo} y {maximo}.")
        except ValueError:
            print("    ⚠ Ingrese un numero valido.")


def calcular_promedio(notas):
    """Calcula el promedio de una lista de notas."""
    if len(notas) == 0:
        return 0.0
    return sum(notas) / len(notas)


def determinar_estado(promedio):
    """Determina si el estudiante aprueba o reprueba."""
    if promedio >= NOTA_MINIMA_APROBACION:
        return "APROBADO"
    else:
        return "REPROBADO"


def determinar_mencion(promedio):
    """Determina la mencion honorifica segun el promedio."""
    # Estructura condicional anidada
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
        return "En recuperacion"
    else:
        return "Reprobado"


def clasificar_rendimiento(promedio):
    """Clasifica el rendimiento usando operadores logicos."""
    # Operadores logicos: and, or, not
    if promedio >= 4.30 and promedio <= NOTA_MAXIMA:
        return "ALTO"
    elif promedio >= 3.30 and promedio < 4.29:
        return "MEDIO"
    elif promedio >= NOTA_MINIMA_APROBACION and promedio < 3.29:
        return "BAJO"
    else:
        return "CRITICO"


# ==============================================================================
# 4. CLASE ESTUDIANTE (POO - Encapsulamiento)
# ==============================================================================

class Estudiante:
    """
    Clase que representa a un estudiante con sus notas.
    #Se está aplicando un principio clave de la POO --> Encapsulamiento.
    """

    # Variable de clase (compartida por todos los objetos)
    _contador_estudiantes = 0

    def __init__(self, nombre, edad, grado):
        """
        Constructor: inicializa un nuevo estudiante.
        self hace referencia al objeto actual.
        """
        Estudiante._contador_estudiantes += 1

        # Atributos de instancia (privados)
        self._id = Estudiante._contador_estudiantes
        self._nombre = nombre
        self._edad = edad
        self._grado = grado
        self._notas = []          # Lista vacia para almacenar notas
        self._promedio = 0.0
        self._estado = ""
        self._mencion = ""
        self._rendimiento = ""

    # ========== GETTERS (accesores) ==========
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

    #Se está aplicando un principio clave de la POO --> Encapsulamiento.
    @property
    def notas(self):
        return self._notas.copy()  # Retorna copia para proteger datos

    @property
    def promedio(self):
        return self._promedio

    @property
    def estado(self):
        return self._estado

    @property
    def mencion(self):
        return self._mencion

    # ========== SETTERS (modificadores) ==========
    @edad.setter
    def edad(self, valor):
        if valor > 0:
            self._edad = valor
        else:
            raise ValueError("La edad debe ser mayor a cero.")

    # ========== METODOS DE INSTANCIA ==========
    def agregar_nota(self, nota):
        """Agrega una nota a la lista del estudiante."""
        if NOTA_MINIMA <= nota <= NOTA_MAXIMA:
            self._notas.append(nota)
        else:
            raise ValueError(f"Nota fuera de rango: {nota}")

    def calcular_resultados(self):
        """Calcula promedio, estado, mencion y rendimiento."""
        self._promedio = calcular_promedio(self._notas)
        self._estado = determinar_estado(self._promedio)
        self._mencion = determinar_mencion(self._promedio)
        self._rendimiento = clasificar_rendimiento(self._promedio)

    def esta_aprobado(self):
        """Retorna True si el estudiante aprobo."""
        return self._estado == "APROBADO"

    # ========== METODO ESPECIAL __str__ ==========
    def __str__(self):
        """Representacion textual del estudiante (para print)."""
        icono = "✅" if self.esta_aprobado() else "❌"
        return (f"{icono} [{self._id:03d}] {self._nombre:<20} "
                f"Edad: {self._edad:2d} | Grado: {self._grado:2d} | "
                f"Prom: {self._promedio:5.1f} | {self._estado}")

    def __repr__(self):
        """Representacion para debugging."""
        return f"Estudiante({self._id}, '{self._nombre}', {self._promedio})"

    def __lt__(self, otro):
        """Compara estudiantes por promedio (menor que)."""
        if not isinstance(otro, Estudiante):
            return NotImplemented
        return self._promedio > otro._promedio  # Mayor promedio = "menor" en orden


# ==============================================================================
# 5. HERENCIA: EstudianteBecado hereda de Estudiante
# ==============================================================================

class EstudianteBecado(Estudiante):
    """
    Clase hija que hereda de Estudiante.
    Representa a un estudiante con beca academica.
    """

    def __init__(self, nombre, edad, grado, porcentaje_beca):
        # Llamar al constructor de la clase padre
        super().__init__(nombre, edad, grado)
        self._porcentaje_beca = porcentaje_beca
        self._tipo_beca = self._clasificar_beca()

    def _clasificar_beca(self):
        """Metodo privado para clasificar la beca."""
        if self._porcentaje_beca >= 80:
            return "Beca Completa"
        elif self._porcentaje_beca >= 50:
            return "Beca Parcial Mayor"
        else:
            return "Beca Parcial Menor"

    @property
    def porcentaje_beca(self):
        return self._porcentaje_beca

    @property
    def tipo_beca(self):
        return self._tipo_beca

    # Sobrescritura de metodo (polimorfismo)
    def calcular_resultados(self):
        """Calcula resultados con bonus por beca."""
        super().calcular_resultados()
        # Los becados tienen un bonus de 2 puntos en su promedio
        # para efectos de mencion (no afecta el promedio real)
        if self.esta_aprobado():
            self._mencion = f"{self._mencion} (Becado)"

    def __str__(self):
        """Sobrescritura del metodo __str__ de la clase padre."""
        base = super().__str__()
        return f"{base} | 🎓 {self._tipo_beca} ({self._porcentaje_beca}%)"


# ==============================================================================
# 6. FUNCIONES DEL MENU PRINCIPAL
# ==============================================================================

def menu_principal():
    """Muestra el menu y retorna la opcion seleccionada."""
    print("\n" + "=" * 60)
    print("  📚 SISTEMA DE GESTION DE NOTAS ESCOLARES")
    print("=" * 60)
    print("  [1] Registrar estudiante regular")
    print("  [2] Registrar estudiante becado")
    print("  [3] Ver lista de estudiantes")
    print("  [4] Ver reporte completo")
    print("  [5] Estadisticas del curso")
    print("  [6] Buscar estudiante por nombre")
    print("  [7] Cargar datos de ejemplo")
    print("  [0] Salir")
    print("=" * 60)

    while True:
        try:
            opcion = int(input("  Seleccione opcion: "))
            if 0 <= opcion <= 7:
                return opcion
            print("    ⚠ Opcion invalida.")
        except ValueError:
            print("    ⚠ Ingrese un numero.")


def registrar_estudiante_regular(estudiantes):
    """Registra un estudiante regular."""
    mostrar_titulo("REGISTRAR ESTUDIANTE REGULAR")

    nombre = leer_texto("Nombre completo: ")
    edad = int(leer_numero("Edad: ", 15, 70))
    grado = int(leer_numero("Grado (1-5): ", 1, 5))

    estudiante = Estudiante(nombre, edad, grado)

    # Ciclo for: solicitar las notas
    print(f"\n  Ingrese las {CANTIDAD_NOTAS} notas del estudiante:")
    for i in range(1, CANTIDAD_NOTAS + 1):
        nota = leer_numero(f"  Nota {i}: ", NOTA_MINIMA, NOTA_MAXIMA)
        estudiante.agregar_nota(nota)

    estudiante.calcular_resultados()
    estudiantes.append(estudiante)

    print(f"\n  ✅ Estudiante registrado exitosamente.")
    print(f"     {estudiante}")
    pausar()


def registrar_estudiante_becado(estudiantes):
    """Registra un estudiante con beca."""
    mostrar_titulo("REGISTRAR ESTUDIANTE BECADO")

    nombre = leer_texto("Nombre completo: ")
    edad = int(leer_numero("Edad: ", 15, 70))
    grado = int(leer_numero("Grado (1-5): ", 1, 5))
    beca = leer_numero("Porcentaje de beca (0-100): ", 0,5.00)

    estudiante = EstudianteBecado(nombre, edad, grado, beca)

    print(f"\n  Ingrese las {CANTIDAD_NOTAS} notas del estudiante:")
    for i in range(1, CANTIDAD_NOTAS + 1):
        nota = leer_numero(f"  Nota {i}: ", NOTA_MINIMA, NOTA_MAXIMA)
        estudiante.agregar_nota(nota)

    estudiante.calcular_resultados()
    estudiantes.append(estudiante)

    print(f"\n  ✅ Estudiante becado registrado exitosamente.")
    print(f"     {estudiante}")
    pausar()


def ver_estudiantes(estudiantes):
    """Muestra la lista de todos los estudiantes."""
    mostrar_titulo("LISTA DE ESTUDIANTES")

    if not estudiantes:
        print("\n  No hay estudiantes registrados.")
        pausar()
        return

    print(f"\n  Total: {len(estudiantes)} estudiantes\n")

    # Ciclo for para recorrer la lista
    for estudiante in estudiantes:
        print(f"  {estudiante}")

    pausar()


def reporte_completo(estudiantes):
    """Genera un reporte completo ordenado por promedio."""
    mostrar_titulo("REPORTE COMPLETO DEL CURSO")

    if not estudiantes:
        print("\n  No hay estudiantes registrados.")
        pausar()
        return

    # Ordenar estudiantes por promedio (mayor primero)
    # Usa el metodo __lt__ definido en la clase
    ordenados = sorted(estudiantes)

    print(f"\n  {'#':<4} {'Nombre':<22} {'Notas':<18} {'Prom':>6} {'Estado':<12} {'Mencion':<18}")
    print("  " + "-" * 78)

    # Enumerate: obtiene indice y valor
    for posicion, est in enumerate(ordenados, 1):
        notas_str = ", ".join(f"{n:.0f}" for n in est.notas)
        icono = "🥇" if posicion == 1 else "🥈" if posicion == 2 else "🥉" if posicion == 3 else "  "
        print(f"  {icono}{posicion:<2} {est.nombre[:20]:<22} {notas_str:<18} "
              f"{est.promedio:>6.1f} {est.estado:<12} {est.mencion}")

    pausar()


def estadisticas_curso(estudiantes):
    """Calcula y muestra estadisticas del curso."""
    mostrar_titulo("ESTADISTICAS DEL CURSO")

    if not estudiantes:
        print("\n  No hay datos suficientes.")
        pausar()
        return

    # Contadores
    total = len(estudiantes)
    aprobados = 0
    reprobados = 0
    suma_promedios = 0.0
    mejor_estudiante = None
    peor_estudiante = None

    # Ciclo for con acumuladores
    for est in estudiantes:
        suma_promedios += est.promedio

        if est.esta_aprobado():
            aprobados += 1
        else:
            reprobados += 1

        # Encontrar mejor y peor
        if mejor_estudiante is None or est.promedio > mejor_estudiante.promedio:
            mejor_estudiante = est
        if peor_estudiante is None or est.promedio < peor_estudiante.promedio:
            peor_estudiante = est

    promedio_curso = suma_promedios / total
    porcentaje_aprobacion = (aprobados / total) * 100

    # Diccionario para grafico
    datos = {"Aprobados": aprobados, "Reprobados": reprobados}

    print(f"\n  📊 ESTADISTICAS GENERALES:")
    print(f"     Total estudiantes: {total}")
    print(f"     Promedio del curso: {promedio_curso:.1f}")
    print(f"     Aprobados: {aprobados} ({porcentaje_aprobacion:.1f}%)")
    print(f"     Reprobados: {reprobados} ({100 - porcentaje_aprobacion:.1f}%)")

    print(f"\n  🏆 MEJOR ESTUDIANTE:")
    print(f"     {mejor_estudiante.nombre} - Promedio: {mejor_estudiante.promedio:.1f}")

    print(f"\n  ⚠ ESTUDIANTE CON MAYOR DIFICULTAD:")
    print(f"     {peor_estudiante.nombre} - Promedio: {peor_estudiante.promedio:.1f}")

    # Grafico de barras ASCII
    print(f"\n  📈 DISTRIBUCION:")
    max_val = max(datos.values()) if datos else 1
    max_val = max(max_val, 1)
    for etiqueta, valor in datos.items():
        barra = "█" * int((valor / max_val) * 30)
        porcentaje = (valor / total * 100) if total > 0 else 0
        print(f"     {etiqueta:<12} │{barra:<30}│ {valor:3d} ({porcentaje:.1f}%)")

    pausar()


def buscar_estudiante(estudiantes):
    """Busca un estudiante por nombre (busqueda parcial)."""
    mostrar_titulo("BUSCAR ESTUDIANTE")

    if not estudiantes:
        print("\n  No hay estudiantes registrados.")
        pausar()
        return

    busqueda = leer_texto("Ingrese nombre o parte del nombre: ").lower()

    # Lista por comprension (list comprehension)
    encontrados = [e for e in estudiantes if busqueda in e.nombre.lower()]

    if encontrados:
        print(f"\n  ✅ Se encontraron {len(encontrados)} resultado(s):\n")
        for e in encontrados:
            print(f"     {e}")
            print(f"        Notas: {e.notas}")
            print(f"        Mencion: {e.mencion}")
            print(f"        Rendimiento: {clasificar_rendimiento(e.promedio)}")
    else:
        print(f"\n  ❌ No se encontraron estudiantes con '{busqueda}'.")

    pausar()


def cargar_ejemplo(estudiantes):
    """Carga datos de ejemplo para demostracion."""
    mostrar_titulo("CARGAR DATOS DE EJEMPLO")

    confirmar = input("  ¿Cargar 8 estudiantes de ejemplo? (s/n): ").strip().lower()
    if confirmar != 's':
        print("  Cancelado.")
        pausar()
        return

    # Lista de tuplas con datos de ejemplo
    datos = [
        ("Ana Maria Lopez", 15, 2, [3.85, 4.90, 3.88, 4.89, 4.10, 4.50]),
        ("Carlos Rodriguez", 16, 2, [4.50, 3.52, 3.38, 4.01, 3.45, 3.78]),
        ("Maria Fernanda Diaz", 2, 2, [4.70, 4.92, 4.88, 4.67, 4.90, 4.92]),
        ("Juan Pablo Perez", 17, 2, [4.10, 3.65, 3.58, 4.70, 4.82, 4.90]),
        ("Sofia Martinez", 15, 2, [4.78, 4.82, 4.80, 4.88, 4.90, 4.92]),
        ("Luis Alberto Torres", 16, 2, [4.92, 4.88, 4.95, 4.87, 4.85, 4.90]),
        ("Diana Carolina Ruiz", 14, 2, [3.55, 3.48, 3.62, 3.78, 3.80, 3.82]),
        ("Pedro Jose Garcia", 17, 2, [4.70, 4.75, 4.72, 4.80, 4.82, 4.85]),
    ]

    for nombre, edad, grado, notas in datos:
        est = Estudiante(nombre, edad, grado)
        for nota in notas:
            est.agregar_nota(nota)
        est.calcular_resultados()
        estudiantes.append(est)

    # Agregar un becado
    becado = EstudianteBecado("Valentina Soto", 15, 9, 75)
    becado.agregar_nota(3.30)
    becado.agregar_nota(4.10)
    becado.agregar_nota(4.50)
    becado.agregar_nota(3.70)
    becado.agregar_nota(3.50)
    becado.agregar_nota(4.30)
    becado.calcular_resultados()
    estudiantes.append(becado)

    print(f"\n  ✅ {len(datos) + 1} estudiantes cargados.")
    pausar()


# ==============================================================================
# 7. FUNCION PRINCIPAL
# ==============================================================================

def main():
    """
    FUNCION PRINCIPAL.

    Inicializa el sistema, crea la lista de estudiantes y gestiona
    el bucle principal del menu interactivo.
    """
    # Lista para almacenar objetos Estudiante
    estudiantes = []

    print("\n" + "=" * 60)
    print("  📚 BIENVENIDO AL SISTEMA DE NOTAS ESCOLARES")
    print("=" * 60)
    print("\n  Este sistema permite:")
    print("    • Registrar estudiantes regulares y becados")
    print("    • Ingresar calificaciones")
    print("    • Calcular promedios automaticamente")
    print("    • Determinar aprobacion y menciones")
    print("    • Generar reportes ordenados")
    print("    • Ver estadisticas del curso")
    print("\n  💡 Sugerencia: Use la opcion [7] para cargar datos de prueba.")
    pausar()

    # Bucle principal (while)
    ejecutando = True
    while ejecutando:
        try:
            opcion = menu_principal()

            # Estructura condicional multiple
            if opcion == 1:
                registrar_estudiante_regular(estudiantes)
            elif opcion == 2:
                registrar_estudiante_becado(estudiantes)
            elif opcion == 3:
                ver_estudiantes(estudiantes)
            elif opcion == 4:
                reporte_completo(estudiantes)
            elif opcion == 5:
                estadisticas_curso(estudiantes)
            elif opcion == 6:
                buscar_estudiante(estudiantes)
            elif opcion == 7:
                cargar_ejemplo(estudiantes)
            elif opcion == 0:
                ejecutando = False
                print("\n" + "=" * 60)
                print("  👋 Gracias por usar el sistema. Hasta pronto!")
                print("=" * 60 + "\n")

        except KeyboardInterrupt:
            print("\n\n  Programa interrumpido.")
            ejecutando = False
        except Exception as e:
            print(f"\n  ❌ Error: {e}")
            pausar()


# ==============================================================================
# 8. PUNTO DE ENTRADA
# ==============================================================================

if __name__ == "__main__":
    """
    Este bloque solo se ejecuta cuando el archivo se corre directamente,
    no cuando se importa como modulo.
    """
    main()
