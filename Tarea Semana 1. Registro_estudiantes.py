
class Estudiante:
    # Constructor de la clase
    def __init__(self, nombre, carrera, semestre, promedio):
        self.nombre = nombre
        self.carrera = carrera
        self.semestre = semestre
        self.promedio = promedio

    # Metodo para mostrar la informacion del estudiante
    def mostrar_informacion(self):
        print("Nombre:", self.nombre)
        print("Carrera:", self.carrera)
        print("Semestre:", self.semestre)
        print("Promedio:", self.promedio)

    # Metodo para verificar el estado academico
    def verificar_promedio(self):
        if self.promedio >= 7:
            print("Estado academico: Aprobado")
        else:
            print("Estado academico: Requiere mejorar su promedio")


# Creacion de dos objetos de la clase Estudiante
estudiante1 = Estudiante("Leonardo Dicrapio", "Tecnologia de la Informacion", 2, 8.5)

estudiante2 = Estudiante("Marilyn Monroe", "Tecnologia de la Informacion", 2, 6.5)


# Utilizacion de los objetos
print("===== REGISTRO DE ESTUDIANTES =====")

print("\n--- Estudiante 1 ---")
estudiante1.mostrar_informacion()
estudiante1.verificar_promedio()

print("\n--- Estudiante 2 ---")
estudiante2.mostrar_informacion()
estudiante2.verificar_promedio()
