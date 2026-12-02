
from menu import mostrar_menu
from validaciones import validar_opcion
from productos import (
    agregar_producto,
    mostrar_productos,
    buscar_producto,
    modificar_producto,
    eliminar_producto,
    mostrar_sin_stock,
    calcular_valor_inventario
)
from almacenamiento import cargar_productos, guardar_productos


productos = cargar_productos()

entrada = 0

while entrada != 8:

    mostrar_menu()

    entrada = validar_opcion()

    if entrada == 1:
        agregar_producto(productos)
        guardar_productos(productos)

    elif entrada == 2:
        mostrar_productos(productos)

    elif entrada == 3:
        buscar_producto(productos)

    elif entrada == 4:
        modificar_producto(productos)
        guardar_productos(productos)

    elif entrada == 5:
        eliminar_producto(productos)
        guardar_productos(productos)

    elif entrada == 6:
        mostrar_sin_stock(productos)

    elif entrada == 7:
        calcular_valor_inventario(productos)

    elif entrada == 8:
        print("\nSaliendo del programa...")
        print("¡Gracias por utilizar el sistema!")
