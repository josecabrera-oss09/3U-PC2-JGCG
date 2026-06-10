# Jose Gabriel Cabrera Gómez
import pyfiglet
from rich.console import Console

console = Console()
from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Gabriel Cabrera")
init()
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.YELLOW)

class Persona:
    def __init__(self, n, e):
        self.nombre = n # Asigna el nombre recibido
        self.edad = e # Asigna la edad recibida
        
    def cumpleaños(self):
        self.edad += 1 # Incrementa la edad en 1
        
p = Persona(input("Ingrese nombre: "), int(input("Ingrese edad:")))

# Llama dos veces al metodo cumpleaños para sumar 2 años
p.cumpleaños()
p.cumpleaños()

# Muestra el resultado con un mensaje bien formado
print(f"{p.nombre} cumple {p.edad} años")