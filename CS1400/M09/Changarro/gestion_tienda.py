# gestion_tienda.py

# Este módulo contiene las funciones para gestionar el inventario de la tienda.
# Crear las 3 funciones que se describen a continuación:
# Una para agregar un producto, debe recibir inventario, nombre y precio.
# Esta debe tener un try except ValueError para manejar el error si el precio no es un número.
# Otra para buscar el precio de un producto, debe recibir inventario y nombre. Utiliza .get()
# Y una última función para listar todos los productos, debe recibir el inventario.
# Tener una opcion por si esta vacio el inventario.

def agregar_producto(inventario, nombre, precio):
    """Agrega o actualiza un producto tras convertir su precio a float.

    Devuelve True si lo guarda y False si el precio es inválido.
    """
    try:
        precio_num = float(precio)
    except ValueError:
        return False

    inventario[nombre] = precio_num
    return True


def buscar_precio(inventario, nombre):
    """Consulta el precio con get(), que devuelve None si el nombre no existe."""
    return inventario.get(nombre)


def listar_productos(inventario):
    """Recorre el inventario y muestra sus precios o avisa si está vacío."""
    if not inventario:
        print("\n> El inventario está vacío.")
        return

    print("\n--- Inventario Actual ---")
    for producto, precio in inventario.items():
        print(f"Producto: {producto} - Precio: ${precio:.2f}")

