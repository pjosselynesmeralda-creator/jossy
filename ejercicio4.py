# Ejercicio 4: Abstracción - ejemplo 2

from abc import ABC, abstractmethod

class DispositivoElectronico(ABC):
    @abstractmethod
    def encender(self):
        pass

    @abstractmethod
    def apagar(self):
        pass

class Celular(DispositivoElectronico):
    def encender(self):
        print("El celular se está encendiendo...")

    def apagar(self):
        print("El celular se está apagando...")

class Laptop(DispositivoElectronico):
    def encender(self):
        print("La laptop está iniciando el sistema...")

    def apagar(self):
        print("La laptop se ha apagado correctamente.")

# Ejecución
cel = Celular()
lap = Laptop()

cel.encender()
cel.apagar()
lap.encender()
lap.apagar()
