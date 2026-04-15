def leer_no_vacio(mensaje):
    while True:
        dato = input(mensaje).strip()
        if dato == "":
            print("Error: este campo no puede estar vacío.")
        else:
            return dato


def leer_entero(mensaje, minimo=None, maximo=None):
    while True:
        dato = input(mensaje).strip()
        try:
            valor = int(dato)

            if minimo is not None and valor < minimo:
                print(f"Error: el valor debe ser >= {minimo}.")
                continue

            if maximo is not None and valor > maximo:
                print(f"Error: el valor debe ser <= {maximo}.")
                continue

            return valor

        except ValueError:
            print("Error: debe ingresar un número entero.")


def validar_hora(hora):
   
    try:
        partes = hora.split(":")
        if len(partes) != 2:
            return False

        h = int(partes[0])
        m = int(partes[1])

        return 0 <= h <= 23 and 0 <= m <= 59

    except:
        return False