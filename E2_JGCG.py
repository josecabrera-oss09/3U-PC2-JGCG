# Jose Gabriel Cabrera Gómez
import pyfiglet
from rich.console import Console

console = Console()
from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Gabriel Cabrera")
init()
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.YELLOW)

class Estudiante():
    
    
    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota
    
    
    def imprimir(self):
        print(f"Nombre:{self.nombre} \nNota: {self.nota}")
        
        
    def resultados(self):
        if self.nota >= 60:
            console.print("✅[bold green]¡Has APROBADO!")
        else:
            console.print("❌[bold red] ¡Has REPROBADO!")
            
# Crear primer objeto Estudiante
estudiante1 = Estudiante(nombre = "Pedro", nota = 80)
estudiante1.imprimir()
estudiante1.resultados()