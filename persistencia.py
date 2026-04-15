import json
import os

DATA_DIR = "data"

def cargar_json(nombre_archivo):
    ruta = os.path.join(DATA_DIR, nombre_archivo)
    if not os.path.exists(ruta):
        return {}
    with open(ruta, "r", encoding="utf-8") as f:
        return json.load(f)

def guardar_json(nombre_archivo, datos):
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
    ruta = os.path.join(DATA_DIR, nombre_archivo)
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)