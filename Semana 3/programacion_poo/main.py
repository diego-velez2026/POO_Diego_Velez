
# Programa principal de registro de mascotas
# Programacion Orientada a Objetos

# Importamos la clase Mascota desde el archivo mascota.py
from mascota import Mascota


# Creacion de dos objetos de la clase Mascota
mascota1 = Mascota("Valentin", "Perro", 3)
mascota2 = Mascota("Michi", "Gato", 2)


# Mostrar informacion de la primera mascota
print("===== REGISTRO DE MASCOTAS =====")

print("\n--- Primera mascota ---")
mascota1.mostrar_informacion()
mascota1.hacer_sonido()


# Mostrar informacion de la segunda mascota
print("\n--- Segunda mascota ---")
mascota2.mostrar_informacion()
mascota2.hacer_sonido()
