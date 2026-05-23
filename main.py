from models import Usuario, Pelicula, Sala, Reserva

def main():
    print("--- REGISTRO MANUAL DE INVENTARIO (10 OBJETOS) ---")
    
    # Evidencia de instanciación (10 objetos de la clase Pelicula)
    p1 = Pelicula(1, "Dune: Part Two", 150.0)
    p2 = Pelicula(2, "Kung Fu Panda 4", 120.0)
    p3 = Pelicula(3, "Godzilla y Kong", 130.0)
    p4 = Pelicula(4, "Garfield", 100.0)
    p5 = Pelicula(5, "Deadpool & Wolverine", 160.0)
    p6 = Pelicula(6, "Intensa Mente 2", 140.0)
    p7 = Pelicula(7, "El Planeta de los Simios", 150.0)
    p8 = Pelicula(8, "Furiosa", 150.0)
    p9 = Pelicula(9, "Alien: Romulus", 140.0)
    p10 = Pelicula(10, "Gladiador 2", 160.0)

    # Imprimiendo los 10 objetos como pide la rúbrica
    peliculas = [p1, p2, p3, p4, p5, p6, p7, p8, p9, p10]
    for p in peliculas:
        print(p.mostrar_detalle())
    
    print("\n--- VALIDACIÓN DE DATOS FINALIZADA ---\n")

    # ==========================================
    # PRUEBA DE RETOS 
    # ==========================================
    print(">>> INICIANDO PROCESO DE RESERVA...")
    usuario_actual = Usuario("Carlos88", 150)
    sala_actual = Sala("04", "IMAX")
    
    print(f"Usuario: {usuario_actual.username} (Puntos: {usuario_actual.puntos})")
    print(f"Película: '{p1.titulo}' | Sala: {sala_actual.numero} ({sala_actual.formato})")
    
    reserva = Reserva(995, usuario_actual, p1, sala_actual)

    # Simulación del error de asiento ocupado
    print("Seleccione sus asientos (separados por coma): A1, A2, B5")
    print("[SISTEMA]: Verificando disponibilidad...")
    exito = reserva.seleccionar_asientos("A1, A2, B5")
    
    if not exito:
        print("[SISTEMA]: Por favor, seleccione asientos disponibles.")
        print("Seleccione sus asientos: A1, A3, B5")
        reserva.seleccionar_asientos("A1, A3, B5")
    
    print(f"Monto base: ${reserva.monto_total:.2f}\n")

    # Simulación de pago y descuento
    print(">>> APLICANDO GESTIÓN COMERCIAL...")
    print("¿Cuenta con código de promoción?: SI")
    print("Código: PROMO_ESTUDIANTE")
    ahorro = reserva.aplicar_descuento("PROMO_ESTUDIANTE")
    
    print(f"\nResumen de Reserva #{reserva.id_reserva}:")
    print(f"Usuario: {reserva.usuario.username}")
    print(f"Función: Dune (20:00 hrs)")
    print(f"Asientos: [{', '.join(reserva.asientos_seleccionados)}]")
    print(f"Total Final: ${reserva.monto_total:.2f} (Ahorraste ${ahorro:.2f})")
    reserva.confirmar_pago()

if __name__ == "__main__":
    main()