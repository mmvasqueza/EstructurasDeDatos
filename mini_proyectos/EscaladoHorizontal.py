class PilaServidor:
    """Representa un nodo de servidor con capacidad limitada (Pila Acotada)."""
    def __init__(self, nombre_nodo, capacidad_maxima):
        self.nombre_nodo = nombre_nodo
        self.capacidad_maxima = capacidad_maxima
        self._peticiones = [] # Estructura interna multidimensional

    def esta_vacia(self):
        return len(self._peticiones) == 0

    def esta_llena(self):
        return len(self._peticiones) >= self.capacidad_maxima

    def recibir_peticion(self, peticion):
        """
        Petición: [id_req, tipo_op, prioridad, datos_multidimensionales]
        ERROR COMÚN DE ESTUDIANTES: Olvidar validar si la pila está llena (Stack Overflow).
        """
        if self.esta_llena():
            raise OverflowError(f"¡Desbordamiento en {self.nombre_nodo}! Servidor saturado.")
        self._peticiones.append(peticion)

    def atender_peticion(self):
        """
        ERROR COMÚN DE ESTUDIANTES: Olvidar validar si la pila está vacía (Stack Underflow).
        """
        if self.esta_vacia():
            raise IndexError(f"¡Subdesbordamiento en {self.nombre_nodo}! No hay peticiones.")
        return self._peticiones.pop()

    def cantidad_actual(self):
        return len(self._peticiones)


class ClusterNube:
    """Simula el escalamiento horizontal moviendo datos entre pilas."""
    def __init__(self):
        self.servidor_primario = PilaServidor("AWS-Primary-Node", capacidad_maxima=3)
        self.servidor_secundario = PilaServidor("AWS-Replica-Overflow", capacidad_maxima=3)
        self.total_solicitudes_procesadas = 0
        self.total_desbordamientos = 0

    def procesar_llegada_solicitud(self, peticion):
        try:
            # Intenta apilar en el servidor primario
            self.servidor_primario.recibir_peticion(peticion)
            print(f"  [✔] Petición {peticion[0]} alojada en Servidor Primario.")
        except OverflowError:
            # Escalamiento horizontal: si el primario falla, salta al secundario
            self.total_desbordamientos += 1
            print(f"  [⚠] Primario lleno. Escalando horizontalmente...")
            try:
                self.servidor_secundario.recibir_peticion(peticion)
                print(f"  [✔] Petición {peticion[0]} derivada al Servidor Secundario.")
            except OverflowError:
                print(f"  [❌] ¡CRÍTICO! Clúster completamente saturado. Petición {peticion[0]} descartada.")

    def simular_atencion(self):
        print("\n--- ATENDIENDO CARGA DE TRABAJO (LIFO) ---")
        # Atiende primero el secundario (último en entrar al clúster general)
        while not self.servidor_secundario.esta_vacia():
            req = self.servidor_secundario.atender_peticion()
            self.total_solicitudes_procesadas += 1
            print(f"  Procesando (Replica): Petición ID {req[0]} - Operación: {req[1]}")
        
        while not self.servidor_primario.esta_vacia():
            req = self.servidor_primario.atender_peticion()
            self.total_solicitudes_procesadas += 1
            print(f"  Procesando (Primario): Petición ID {req[0]} - Operación: {req[1]}")


# === BLOQUE DE PRUEBA / SIMULACIÓN ===
if __name__ == "__main__":
    cluster = ClusterNube()

    # Cola de solicitudes entrantes (Matriz multidimensional: [ID, Tipo, Prioridad, [Datos]] )
    flujo_entrante = [
        [101, "SELECT", 1, ["db_users", "active"]],
        [102, "UPDATE", 2, ["db_config", "timeout=30"]],
        [103, "INSERT", 1, ["db_logs", "error_code=500"]],
        [104, "DELETE", 3, ["db_sessions", "expired"]],  # Aquí debe saltar el escalamiento
        [105, "SELECT", 1, ["db_products", "stock"]],
        [106, "INSERT", 2, ["db_metrics", "cpu=85%"]],
        [107, "UPDATE", 1, ["db_users", "role=admin"]]   # Aquí debe saturar el secundario
    ]

    print("=== INICIANDO SIMULACIÓN DE TRÁFICO WEB ===")
    for req in flujo_entrante:
        cluster.procesar_llegada_solicitud(req)

    cluster.simular_atencion()

    print(f"\n📊 MÉTRICAS FINALES DEL CLÚSTER:")
    print(f"   Total solicitudes procesadas: {cluster.total_solicitudes_procesadas}")
    print(f"   Eventos de escalamiento (Desbordamientos controlados): {cluster.total_desbordamientos}")