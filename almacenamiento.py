
import json
import os


RUTA_ARCHIVO = os.path.join(
    os.path.dirname(__file__),
    "datos",
    "productos.json"
)


def cargar_productos():

    carpeta = os.path.dirname(RUTA_ARCHIVO)

    if not os.path.exists(carpeta):
        os.makedirs(carpeta)

    if not os.path.exists(RUTA_ARCHIVO):
        guardar_productos([])
        return []

    try:
        with open(RUTA_ARCHIVO, "r", encoding="utf-8") as archivo:
            productos = json.load(archivo)

            return productos

    except json.JSONDecodeError:
        print("Error: el archivo de productos está dañado.")
        return []

    except OSError:
        print("Error al cargar los productos.")
        return []


def guardar_productos(productos):

    try:
        with open(RUTA_ARCHIVO, "w", encoding="utf-8") as archivo:
            json.dump(productos, archivo, indent=4, ensure_ascii=False)

    except OSError:
        print("Error al guardar los productos.")
