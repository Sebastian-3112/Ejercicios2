import math
import datetime
import random


def demo_math() -> None:
    numero = 81
    print("== math ==")
    print(f"sqrt({numero}) = {math.sqrt(numero)}")  # 1) math.sqrt
    print(f"factorial(6) = {math.factorial(6)}")  # 2) math.factorial


def demo_datetime() -> None:
    ahora = datetime.datetime.now()  # 1) datetime.datetime.now
    dentro_de_una_semana = ahora + datetime.timedelta(days=7)  # 2) datetime.timedelta

    print("\n== datetime ==")
    print("Ahora:", ahora.strftime("%Y-%m-%d %H:%M:%S"))  # extra: strftime
    print("Dentro de 7 días:", dentro_de_una_semana.strftime("%Y-%m-%d %H:%M:%S"))


def demo_random() -> None:
    print("\n== random ==")
    print("Número aleatorio entre 1 y 10:", random.randint(1, 10))  # 1) random.randint

    colores = ["rojo", "verde", "azul", "amarillo"]
    print("Color aleatorio:", random.choice(colores))  # 2) random.choice


if __name__ == "__main__":
    demo_math()
    demo_datetime()
    demo_random()
