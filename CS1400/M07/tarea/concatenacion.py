""" 
M7 Laboratorio presencial:
Elije una pareja para entrevistar.
La concatenación de cadenas para aprender a usar + y unir cadenas de texto.
Incluir espacios manualmente (" "), y combinar entrada del usuario con otros textos.
"""

# TODO Tarea 1: Escribe una linea de bienvenida a este programa 
print("Bienvenido al programa de concatenacicn de cadenas de texto.")

# TODO Tarea 2: Solicitar datos del usuario. 
# Usar tres variables: nombre, apellido, y cancion.
# ## Entrevista algun companero(a) para averiguar su cancion preferida y su nombrecompleto.
nombre = input("pf escribe tu primer nombre: ")
apellido = input("pf escribe tu apellido: ")
cancion = input("pf escribe el nombre de una cancion que te guste: ")

# Una manera de validar entradas vacías
# Toma en cuenta que cambios podrias realizar si tienen un segundo nombre, y/o un segundo apellido.
# La meta es obtener su nombre completo.

if not nombre.strip():
    print("Por favor, escribe tu primer nombre.")
    exit()

if not apellido.strip():
    print("Por favor, escribe tu apellido.")
    exit()

if not cancion.strip():
    print("Por favor, escribe el nombre de una canción que te guste.")
    exit()

# Formatear entrada: capitalizar nombres
capitalize_name = lambda name: name.strip().capitalize()
# Agregar nuevos variables si es necesario.
nombre = capitalize_name(nombre)
apellido = capitalize_name(apellido)
cancion = cancion.strip().title()
# agregar un espacio entre el nombre y el apellido para formar el nombre completo
#nombre_completo = nombre + " " + apellido

# TODO Tarea 3: Crear un variable llamado nombre_completo para juntar
#  (concatenar) todos los nombres ingresados, usando los espacios adecuado.
nombre_completo = nombre + " " + apellido


# TODO Tarea 4: Mostrar el resultado con alguna frase como por ejemplo, "Tu nombre completo es  ___ "
print("Tu nombre completo es:", nombre_completo)


# TODO Tarea 5: Crear un ultimo variable, y agruegale más texto concatenado.
# Puede ser un saludo, o un piropo que incluya el variable para la cancion.
# Por ejemplo, "Hola ___, me encanta que tu cancion favorita sea ___! "
# Imprimir a la terminal
texto_final = "Hola " + nombre_completo + ", me encanta que tu cancion favorita sea " + cancion + "!"
print(texto_final)
