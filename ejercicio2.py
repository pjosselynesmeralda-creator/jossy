# Ejercicio 2: Herencia en Python

# Clase padre
class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def mostrar_datos(self):
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad}")

# Clase hija que hereda de Persona
class Estudiante(Persona):
    def __init__(self, nombre, edad, carrera):
        # Se llama al constructor de la clase padre
        super().__init__(nombre, edad)
        self.carrera = carrera

    def mostrar_informacion(self):
        # Se usa método heredado y se añade información propia
        self.mostrar_datos()
        print(f"Carrera: {self.carrera}")

# Ejecución
estudiante1 = Estudiante("Josselyn", 20, "Diseño y Programación Web")
estudiante1.mostrar_informacion()
