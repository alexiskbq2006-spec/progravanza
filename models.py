class Usuario:
    def __init__(self, username, puntos):
        self.username = username
        self.puntos = puntos

    def mostrar_detalle(self):
        return f"Usuario: {self.username} (Puntos: {self.puntos})"

class Pelicula:
    def __init__(self, id_pelicula, titulo, precio_base):
        self.id_pelicula = id_pelicula
        self.titulo = titulo
        self.precio_base = precio_base

    def mostrar_detalle(self):
        return f"ID: {self.id_pelicula} | Película: {self.titulo} (${self.precio_base})"

class Sala:
    def __init__(self, numero, formato):
        self.numero = numero
        self.formato = formato
        # Simulamos que el asiento A2 ya fue reservado antes
        self.asientos_ocupados = ['A2', 'B1', 'C3']

    def verificar_asiento(self, asiento):
        # Si el asiento está en la lista de ocupados, devuelve False
        if asiento in self.asientos_ocupados:
            return False
        return True

    def ocupar_asiento(self, asiento):
        self.asientos_ocupados.append(asiento)

class Reserva:
    def __init__(self, id_reserva, usuario, pelicula, sala):
        self.id_reserva = id_reserva
        self.usuario = usuario
        self.pelicula = pelicula
        self.sala = sala
        self.asientos_seleccionados = []
        self.monto_total = 0.0
        self.estado = "PENDIENTE"

    def seleccionar_asientos(self, asientos_str):
        # Separamos los asientos por coma y quitamos espacios
        lista_asientos = [asiento.strip() for asiento in asientos_str.split(",")]
        
        for asiento in lista_asientos:
            if not self.sala.verificar_asiento(asiento):
                print(f"[ERROR]: El asiento {asiento} ya está ocupado por la Reserva #882.")
                return False
        
        # Si pasamos la validación, ocupamos los asientos
        for asiento in lista_asientos:
            self.sala.ocupar_asiento(asiento)
            self.asientos_seleccionados.append(asiento)
        
        print(f"[OK]: Asientos {', '.join(self.asientos_seleccionados)} bloqueados con éxito.")
        # Calculamos el monto multiplicando cantidad de asientos por precio base
        self.monto_total = len(self.asientos_seleccionados) * self.pelicula.precio_base
        return True

    def aplicar_descuento(self, codigo):
        if codigo == "PROMO_ESTUDIANTE":
            descuento = self.monto_total * 0.20
            self.monto_total -= descuento
            print("[SISTEMA]: Validando código... ¡ÉXITO! (Descuento del 20% aplicado).")
            return descuento
        return 0.0

    def confirmar_pago(self):
        self.estado = "PAGADA"
        print(f"Estado: {self.estado}. Ticket generado en PDF.")