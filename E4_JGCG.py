# Jose Gabriel Cabrera Gómez
import pyfiglet
from rich.console import Console

console = Console()
from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Gabriel Cabrera")
init()
print(Fore.CYAN + titulo + Style.RESET_ALL)
print(Fore.YELLOW)

class Calculadora():
    def __init__(self, num1, num2):
        self._num1 = num1 # Almacena el primer numero
        self._num2 = num2 # Almacena el segundo numero
        
    def suma(self):
        resultado = self._num1 + self._num2 # Suma los dos numero
        print(f"➕ El resultado de la suma es: {self._num1} + {self._num2} = {resultado}")
        
    def resta(self):
        resultado = self._num1 - self._num2 # Resta los dos numero
        print(f"➖ El resultado de la resta es: {self._num1} - {self._num2} = {resultado}")
        
    def division(self):
        resultado = self._num1 / self._num2 # Division los dos numero
        print(f"➗ El resultado de la division es: {self._num1} / {self._num2} = {resultado}")
        
    def multiplicacion(self):
        resultado = self._num1 * self._num2 # Multiplica los dos numero
        print(f"✖️  El resultado de la multiplicacion es: {self._num1} * {self._num2} = {resultado}")
        
# Crear objetos y realizar operaciones
operacion = Calculadora(num1 = 10, num2 = 5)
operacion.suma()
        
operacion = Calculadora(num1 = 20, num2 = 5)
operacion.resta()

operacion = Calculadora(num1 = 15, num2 = 3)
operacion.division()

operacion = Calculadora(num1 = 8, num2 = 4)
operacion.multiplicacion()