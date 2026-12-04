"""
NOMBRE: Tito Huerta
MODULO 4 - PROYECTO - TAREA 1
Un programa para encontrar el cuadrado de un número y evaluar condiciones.
"""

num = int(input("Ingresa un número entero: "))

# TODO Tarea 1: Crear una variable para almacenar el cuadrado (debe ser el numero base multiplicado por sí mismo)
cuadrado = num ** 2  # Reemplaza con tu código

# Mostrar el resultado con un f-string 
print(f"El cuadrado de {num} es: {cuadrado}")

# Salida esperada:
# El cuadrado de 4 es: 16


# TODO Tarea 2: Usa un operador de comparación para verificar si el número es positivo (mayor que 0).
# Guarda el valor booleano (True o False) en una variable llamada 'es_positivo'.
es_positivo = num > 0  # Reemplaza con tu código


# TODO Tarea 3: Agrega una estructura if/else 
# Si el número es positivo, imprime un mensaje diciendo que lo es. De lo contrario, imprime otro mensaje.
# if ____________:
#     print("El número es positivo.")
# else:
#     print("El número no es positivo.")
