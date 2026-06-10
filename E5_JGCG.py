# Jose Gabriel Cabrera Gómez
import pyfiglet
from rich.console import Console

console = Console()
from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Gabriel Cabrera")
init()
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.YELLOW)

class Fabrica():
    def __init__(self, llantas, color, precio):
        self._llantas = llantas
        self._color = color
        self._precio = precio
        
class Moto(Fabrica):
    def cantidad(self):
        print("La cantidad de llantas: {}\nEl color es: {}\nEl precio es: {}".format(
              self._llantas, self._color, self._precio))
        
class Carro(Fabrica):
    def cantidad(self):
        print("La cantidad de llantas: {}\n El color es: {}\n El precio es: {}".format(
        self._llantas, self._color, self._precio))
        
# Crear objeto tipo Moto
print("OBJETO = moto")
moto = Moto(llantas=2, color = "Gris", precio = "Q. 200")
moto.cantidad()

# Crear un objeto tipo Carro
print("OBJETO = carro")
carro = Carro(llantas=4, color = "Negro", precio = "Q. 600")
carro.cantidad()