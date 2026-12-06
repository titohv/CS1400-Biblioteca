"""
Este programa debe darle al usuario la opción de elegir una comida de una lista.
El código asegura que lo ingresado sea legible (en minúsculas) y lo compara con una lista usando lógica if/else.
Al final, muestra un mensaje explicando de dónde es originaria esa comida.
"""

# TODO #1:
# Imprime un mensaje de bienvenida al programa de comidas de Latinoamérica.
print("Bienvenido al programa de comidas de Latinoamérica.")

# TODO #2:
# Muestra al usuario una lista de al menos 5 opciones de comidas para elegir.
print("Opciones: Ceviche, Patacones, Caldo de Gallina, Cazuela, Sudado")

# TODO #3:
# Guarda lo que el usuario escribió en una variable llamada `comida`.
comida = input("¿Qué comida quieres conocer? ").strip().lower()

# TODO #4:
# Convierte lo ingresado a minúsculas para asegurar la comparación correcta.   
comida = comida.lower()

# TODO #5:
# Usa una estructura if / elif / else para verificar la comida elegida.
# Imprime un mensaje con el país de origen para cada comida.
if comida == "ceviche":
    print("El ceviche es típico de Perú.")
elif comida == "patacones":
    print("Los patacones son típicos de Colombia.")
elif comida == "caldo de gallina":
    print("El caldo de gallina es típico de Perú.")
elif comida == "cazuela":
    print("La cazuela es típica de Venezuela.")
elif comida == "sudado":
    print("El sudado es típico de Ecuador.")
else:
    print("Lo siento, no tenemos información sobre esa comida.")

## Ejemplo de salida esperada:
"""
Bienvenido al programa de comidas de Latinoamérica.
Opciones: tacos, arepas, ceviche, pupusas, empanadas
¿Qué comida quieres conocer? Tacos
Los tacos son típicos de México.
"""
