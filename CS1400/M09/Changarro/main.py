# main.py
# Este es el programa principal para gestionar la tienda.
import json
from pathlib import Path

from gestion_tienda import agregar_producto, buscar_precio, listar_productos

ARCHIVO_INVENTARIO = Path(__file__).with_name("inventario.json")


def mostrar_menu():
    print("\n--- MENÚ DE LA TIENDITA ---")
    print("1. Ver productos")
    print("2. Agregar o actualizar producto")
    print("3. Buscar precio")
    print("4. Salir")


def ejecutar_programa():
    inventario = {}

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (1-4): ")

        if opcion == "1":
            listar_productos(inventario)

        elif opcion == "2":
            nombre = input("Nombre del producto: ")
            precio = input("Precio: ")
            exito = agregar_producto(inventario, nombre, precio)
            if exito:
                print(f"✅ '{nombre}' guardado correctamente.")
            else:
                print("❌ Error: El precio debe ser un número (ej: 10.50).")

        elif opcion == "3":
            nombre = input("¿Qué producto buscas?: ")
            precio = buscar_precio(inventario, nombre)
            if precio is not None:
                print(f"🔍 El precio de '{nombre}' es ${precio:.2f}")
            else:
                print(f"⚠️ El producto '{nombre}' no existe.")

        elif opcion == "4":
            try:
                datos = json.dumps(inventario, ensure_ascii=False, indent=4)
                archivo_temporal = ARCHIVO_INVENTARIO.with_suffix(".tmp")
                archivo_temporal.write_text(datos + "\n", encoding="utf-8")
                archivo_temporal.replace(ARCHIVO_INVENTARIO)
            except OSError as error:
                print(f"❌ No se pudo guardar el inventario: {error}")
                continue

            print(f"Inventario guardado en {ARCHIVO_INVENTARIO.name}.")
            print("Saliendo del sistema... ¡Buen día!")
            break
        
        else:
            print("🚫 Opción no válida, intenta de nuevo.")

# El programa se ejecutará desde aquí
if __name__ == "__main__":
    ejecutar_programa()
