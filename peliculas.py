from persistencia import cargar_json, guardar_json
from validaciones import leer_no_vacio, leer_entero

ARCHIVO = "peliculas.json"
peliculas = cargar_json(ARCHIVO)

def registrar_pelicula():
    print("\n--- Registrar película ---")
    cod = leer_no_vacio("Código de película: ")

    if cod in peliculas:
        print("Error: ya existe una película con ese código.")
        return

    nombre = leer_no_vacio("Nombre: ")
    genero = leer_no_vacio("Género: ")
    duracion = leer_entero("Duración en minutos: ", minimo=1)

    peliculas[cod] = {
        "nombre": nombre,
        "genero": genero,
        "duracion": duracion
    }

    guardar_json(ARCHIVO, peliculas)
    print("Película registrada correctamente.")
