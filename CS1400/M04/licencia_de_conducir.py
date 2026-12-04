"""
NOMBRE: Tito Huerta
MODULO 4 - TAREA 2
"""

"""
TODO
Crea un programa interactivo que evalúe si una persona mayor de edad está en
condiciones de conducir. Usa como referencia lo visto en la M3 Tarea de Sentencias.
Requisitos:
Entrada de datos: Solicita la edad del usuario y al menos 2 o 3 condiciones
 adicionales.
Sentencias de control: Usa estructuras condicionales (if, else if, else)
 y operadores lógicos (AND, OR, NOT) para evaluar la combinación de datos.
Salida clara: Muestra un mensaje personalizado indicando si la persona puede
 conducir o si debe entregar las llaves inmediatamente.
¡Usa tu creatividad! 
 Piensa en situaciones cómicas o extremas de la vida real.
   ¿Qué imprudencia o descuido no le permitirías a tu abuela antes de subirse al auto?
     (Ejemplo: "¿Olvidó los lentes en la cocina?")
"""
if __name__ == "__main__":
    edad = int(input("Ingresa tu edad: "))
    lentes = input("¿Olvidaste tus lentes en la cocina? (si/no): ").strip().lower()
    alcohol = input("¿Has consumido alcohol recientemente? (si/no): ").strip().lower()

    if edad >= 18 and lentes == "no" and alcohol == "no":
        print("¡Felicidades! Puedes conducir de manera segura.")
    else:
        print("¡Alerta! No estás en condiciones de conducir. Entrega las llaves inmediatamente.")