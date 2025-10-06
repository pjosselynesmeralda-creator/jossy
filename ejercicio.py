# Ejercicio 1: Métodos especiales en Python

class Persona:
    def __init__(self, nombre, edad):
        # Método constructor: inicializa los atributos
        self.nombre = nombre
        self.edad = edad
        print(f"Se ha creado una persona llamada {self.nombre}")

    def __str__(self):
        # Método especial para mostrar información en texto
        return f"Nombre: {self.nombre}, Edad: {self.edad} años"

    def __del__(self):
        # Método destructor: se ejecuta al eliminar el objeto
        print(f"El objeto {self.nombre} ha sido eliminado.")

# Ejecución del programa
persona1 = Persona("Josselyn", 18)
print(persona1)  # Muestra los datos con __str__()
del persona1     # Llama al destructor __del__()
