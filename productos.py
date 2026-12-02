
from validaciones import validar_nombre, validar_precio, validar_cantidad


def agregar_producto(productos):

    print("\n--- AGREGAR PRODUCTO ---")

    nombre = validar_nombre()
    precio = validar_precio()
    cantidad = validar_cantidad()

    producto = {
        "nombre": nombre,
        "precio": precio,
        "cantidad": cantidad
    }

    productos.append(producto)

    print("\nProducto agregado correctamente.")


def mostrar_productos(productos):

    if len(productos) == 0:
        print("\nNo hay productos cargados.")

    else:
        print("\n--- LISTA DE PRODUCTOS ---")

        for posicion, p in enumerate(productos, start=1):

            print(f"\nProducto {posicion}")
            print(f"Nombre: {p['nombre']}")
            print(f"Precio: ${p['precio']:.2f}")
            print(f"Cantidad: {p['cantidad']}")


def buscar_producto(productos):

    if len(productos) == 0:
        print("\nNo hay productos cargados para buscar.")

    else:
        print("\n--- BUSCAR PRODUCTO ---")

        buscar = validar_nombre()

        encontrados = False

        for p in productos:

            if buscar.lower() in p["nombre"].lower():

                print(f"\nNombre: {p['nombre']}")
                print(f"Precio: ${p['precio']:.2f}")
                print(f"Cantidad: {p['cantidad']}")

                encontrados = True

        if not encontrados:
            print("\nEl producto no se encuentra en la lista.")


def modificar_producto(productos):

    if len(productos) == 0:
        print("\nNo hay productos para modificar.")

    else:
        print("\n--- MODIFICAR PRODUCTO ---")

        mostrar_productos(productos)

        while True:
            try:
                posicion = int(input(
                    "\nIngrese el número del producto que desea modificar: "
                ))

                if 1 <= posicion <= len(productos):
                    break

                else:
                    print("Posición inválida.")

            except ValueError:
                print("Ingrese un número entero válido.")

        producto = productos[posicion - 1]

        print(f"\nModificando: {producto['nombre']}")

        producto["precio"] = validar_precio()
        producto["cantidad"] = validar_cantidad()

        print("\nProducto modificado correctamente.")


def eliminar_producto(productos):

    if len(productos) == 0:
        print("\nNo hay productos para eliminar.")

    else:
        print("\n--- ELIMINAR PRODUCTO ---")

        mostrar_productos(productos)

        while True:
            try:
                posicion = int(input(
                    "\nIngrese el número del producto que desea eliminar: "
                ))

                if 1 <= posicion <= len(productos):

                    producto_eliminado = productos.pop(posicion - 1)

                    print(
                        f"\nEl producto '{producto_eliminado['nombre']}' "
                        "fue eliminado correctamente."
                    )

                    break

                else:
                    print("Posición inválida.")

            except ValueError:
                print("Ingrese un número entero válido.")


def mostrar_sin_stock(productos):

    if len(productos) == 0:
        print("\nNo hay productos cargados.")

    else:
        print("\n--- PRODUCTOS SIN STOCK ---")

        encontrados = False

        for p in productos:

            if p["cantidad"] == 0:

                print(f"\nNombre: {p['nombre']}")
                print(f"Precio: ${p['precio']:.2f}")

                encontrados = True

        if not encontrados:
            print("\nTodos los productos tienen stock disponible.")


def calcular_valor_inventario(productos):

    if len(productos) == 0:
        print("\nNo hay productos cargados.")

    else:
        total = 0

        for p in productos:
            total += p["precio"] * p["cantidad"]

        print("\n--- VALOR DEL INVENTARIO ---")
        print(f"Valor total del inventario: ${total:.2f}")
