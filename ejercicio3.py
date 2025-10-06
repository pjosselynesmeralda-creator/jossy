# Ejercicio 3: Abstracción - ejemplo 1

from abc import ABC, abstractmethod

class FiguraGeometrica(ABC):
    # Clase abstracta: no se puede instanciar
    @abstractmethod
    def area(self):
        pass  # Método abstracto que será implementado por las subclases

# Clases hijas que implementan el método abstracto
class Cuadrado(FiguraGeometrica):
    def __init__(self, lado):
        self.lado = lado

    def area(self):
        return self.lado ** 2

class Circulo(FiguraGeometrica):
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return 3.1416 * (self.radio ** 2)

# Ejecución
cuadrado1 = Cuadrado(4)
circulo1 = Circulo(3)

print(f"Área del cuadrado: {cuadrado1.area()}")
print(f"Área del círculo: {circulo1.area()}")
