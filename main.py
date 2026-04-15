from peliculas import registrar_pelicula
from funciones import registrar_funcion
from reservas import (
    reservar_silla,
    cancelar_reserva,
    consultar_ocupacion,
    funcion_con_mas_reservas,
    listar_reservas_funcion
)

def menu():
    print("\n===== SISTEMA DE RESERVAS =====")
    print("1. Registrar película")
    print("2. Registrar función")
    print("3. Reservar silla")
    print("4. Cancelar reserva")
    print("5. Consultar ocupación")
    print("6. Función con más reservas")
    print("7. Listar reservas de una función")
    print("8. Salir")

def main():
    while True:
        menu()
        op = input("Opción: ").strip()

        if op == "1": registrar_pelicula()
        elif op == "2": registrar_funcion()
        elif op == "3": reservar_silla()
        elif op == "4": cancelar_reserva()
        elif op == "5": consultar_ocupacion()
        elif op == "6": funcion_con_mas_reservas()
        elif op == "7": listar_reservas_funcion()
        elif op == "8":
            print("Saliendo del sistema.")
            break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    main()
