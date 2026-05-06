import math
import datetime
import random


def demo_math() -> None:
    numero = 81
    print("== math ==")
    print(f"sqrt({numero}) = {math.sqrt(numero)}")  
    print(f"factorial(6) = {math.factorial(6)}")  


def demo_datetime() -> None:
    ahora = datetime.datetime.now()  
    dentro_de_una_semana = ahora + datetime.timedelta(days=7)  

    print("\n== datetime ==")
    print("Ahora:", ahora.strftime("%Y-%m-%d %H:%M:%S"))  
    print("Dentro de 7 días:", dentro_de_una_semana.strftime("%Y-%m-%d %H:%M:%S"))


def demo_random() -> None:
    print("\n== random ==")
    print("Número aleatorio entre 1 y 10:", random.randint(1, 10))  

    colores = ["rojo", "verde", "azul", "amarillo"]
    print("Color aleatorio:", random.choice(colores))  


if __name__ == "__main__":
    demo_math()
    demo_datetime()
    demo_random()
