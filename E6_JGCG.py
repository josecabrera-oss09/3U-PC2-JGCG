# Jose Gabriel Cabrera Gómez
import pyfiglet
from rich.console import Console

console = Console()
from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Gabriel Cabrera")
init()
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.YELLOW)

# Clase base Marino
class Marino():
    def hablar(self):
        print("🐬 Hola soy un animal marino!")
        
class Pulpo(Marino):
    def hablar(self):
        print("🐙 Hola soy un pulpo!")
        
class Foca(Marino):
    def hablar(self, mensaje):
        self.mensaje = mensaje
        print(mensaje)
        
marino = Marino()
marino.hablar() 

pulpo = Pulpo()
pulpo.hablar()

foca = Foca()
foca.hablar("🦭  Hola soy una foca!")