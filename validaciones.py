
def validar_opcion():

    while True:
        try:
            opcion = int(input("Seleccione una opción: "))

            if 1 <= opcion <= 8:
                return opcion

            else:
                print("Error: seleccione una opción del 1 al 8.")

        except ValueError:
            print("Error: debe ingresar un número entero.")


def validar_nombre():

    while True:
        nombre = input("Ingrese el nombre del producto: ").strip()

        if nombre != "":
            return nombre

        else:
            print("El nombre no puede estar vacío.")


def validar_precio():

    while True:
        try:
            precio = float(input("Ingrese el precio del producto: $"))

            if precio >= 0:
                return precio

            else:
                print("El precio no puede ser negativo.")

        except ValueError:
            print("Ingrese un precio válido.")


def validar_cantidad():

    while True:
        try:
            cantidad = int(input("Ingrese la cantidad del producto: "))

            if cantidad >= 0:
                return cantidad

            else:
                print("La cantidad no puede ser negativa.")

        except ValueError:
            print("Ingrese una cantidad entera válida.")
