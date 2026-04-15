from persistencia import cargar_json, guardar_json
from peliculas import peliculas
from validaciones import leer_no_vacio, leer_entero, validar_hora


ARCHIVO = "funciones.json"
funciones = cargar_json(ARCHIVO)

def registrar_funcion():
    print("\n--- Registrar función ---")
    cod_func = leer_no_vacio("Código de función: ")

    if cod_func in funciones:
        print("Error: ya existe una función con ese código.")
        return

    cod_pelicula = leer_no_vacio("Código de película: ")

    if cod_pelicula not in peliculas:
        print("Error: la película no existe.")
        return

    sala = leer_no_vacio("Sala: ")

    while True:
        hora = leer_no_vacio("Hora (HH:MM): ")
        if validar_hora(hora):
            break
        print("Error: formato de hora inválido.")

    total_sillas = leer_entero("Cantidad total de sillas: ", minimo=1)

    funciones[cod_func] = {
        "cod_pelicula": cod_pelicula,
        "sala": sala,
        "hora": hora,
        "total_sillas": total_sillas,
        "sillas_ocupadas": []
    }

    guardar_json(ARCHIVO, funciones)
    print("Función registrada correctamente.")
