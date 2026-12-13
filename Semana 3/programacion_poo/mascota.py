
# Clase que representa a una mascota

class Mascota:

    # Constructor de la clase
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Metodo para mostrar la informacion de la mascota
    def mostrar_informacion(self):
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad:", self.edad, "años")

    # Metodo para mostrar el sonido de la mascota
    def hacer_sonido(self):
        if self.especie.lower() == "perro":
            print("Sonido: Guau, guau")
        elif self.especie.lower() == "gato":
            print("Sonido: Miau, miau")
        else:
            print("Sonido: La mascota emite su sonido caracteristico")
