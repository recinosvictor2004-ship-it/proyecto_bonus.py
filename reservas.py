from persistencia import cargar_json, guardar_json
from funciones import funciones
from peliculas import peliculas
from validaciones import leer_no_vacio, leer_entero

ARCHIVO = "reservas.json"
reservas = cargar_json(ARCHIVO)


def reservar_silla():
    print("\n--- Reservar silla ---")
    cod_reserva = leer_no_vacio("Código de reserva: ")

    if cod_reserva in reservas:
        print("Error: ya existe una reserva con ese código.")
        return

    cliente = leer_no_vacio("Nombre del cliente: ")
    cod_funcion = leer_no_vacio("Código de función: ")

    if cod_funcion not in funciones:
        print("Error: la función no existe.")
        return

    funcion = funciones[cod_funcion]
    total = funcion["total_sillas"]

    num_silla = leer_entero(f"Número de silla (1-{total}): ", minimo=1, maximo=total)

    if num_silla in funcion["sillas_ocupadas"]:
        print("Error: silla ya ocupada.")
        return

    reservas[cod_reserva] = {
        "cliente": cliente,
        "cod_funcion": cod_funcion,
        "num_silla": num_silla
    }

    funcion["sillas_ocupadas"].append(num_silla)

    guardar_json("reservas.json", reservas)
    guardar_json("funciones.json", funciones)

    print("Reserva realizada correctamente.")


def cancelar_reserva():
    print("\n--- Cancelar reserva ---")
    cod_reserva = leer_no_vacio("Código de reserva: ")

    if cod_reserva not in reservas:
        print("Error: la reserva no existe.")
        return

    reserva = reservas[cod_reserva]
    cod_funcion = reserva["cod_funcion"]
    num_silla = reserva["num_silla"]

    funciones[cod_funcion]["sillas_ocupadas"].remove(num_silla)
    del reservas[cod_reserva]

    guardar_json("reservas.json", reservas)
    guardar_json("funciones.json", funciones)

    print("Reserva cancelada correctamente.")


def consultar_ocupacion():
    print("\n--- Consultar ocupación ---")
    cod_funcion = leer_no_vacio("Código de función: ")

    if cod_funcion not in funciones:
        print("Error: la función no existe.")
        return

    f = funciones[cod_funcion]
    p = peliculas[f["cod_pelicula"]]

    total = f["total_sillas"]
    ocupadas = len(f["sillas_ocupadas"])
    disponibles = total - ocupadas
    porcentaje = (ocupadas / total) * 100

    print(f"\nPelícula: {p['nombre']}")
    print(f"Sala: {f['sala']}")
    print(f"Hora: {f['hora']}")
    print(f"Total sillas: {total}")
    print(f"Reservadas: {ocupadas}")
    print(f"Disponibles: {disponibles}")
    print(f"Ocupación: {porcentaje:.2f}%")


def funcion_con_mas_reservas():
    print("\n--- Función con más reservas ---")

    if not funciones:
        print("No hay funciones registradas.")
        return

    max_res = -1
    mejores = []

    for cod, f in funciones.items():
        cant = len(f["sillas_ocupadas"])
        if cant > max_res:
            max_res = cant
            mejores = [cod]
        elif cant == max_res:
            mejores.append(cod)

    print(f"Máximo de reservas: {max_res}")
    for cod in mejores:
        f = funciones[cod]
        p = peliculas[f["cod_pelicula"]]
        print(f"- {cod} | {p['nombre']} | Sala {f['sala']} | {f['hora']}")


def listar_reservas_funcion():
    print("\n--- Listar reservas ---")
    cod_funcion = leer_no_vacio("Código de función: ")

    if cod_funcion not in funciones:
        print("Error: la función no existe.")
        return

    print(f"\nReservas para función {cod_funcion}:")
    encontrado = False

    for cod, r in reservas.items():
        if r["cod_funcion"] == cod_funcion:
            encontrado = True
            print(f"- {cod} | {r['cliente']} | Silla {r['num_silla']}")

    if not encontrado:
        print("No hay reservas.")