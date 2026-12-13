
# Programa de registro de mascotas
# Programacion Tradicional

# Funcion para registrar los datos de una mascota
def registrar_mascota():
    print("===== REGISTRO DE MASCOTA =====")

    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = int(input("Ingrese la edad de la mascota: "))

    return nombre, especie, edad


# Funcion para mostrar la informacion registrada
def mostrar_mascota(nombre, especie, edad):
    print("\n===== INFORMACION DE LA MASCOTA =====")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad:", edad, "años")


# Ejecucion del programa
nombre, especie, edad = registrar_mascota()

mostrar_mascota(nombre, especie, edad)
