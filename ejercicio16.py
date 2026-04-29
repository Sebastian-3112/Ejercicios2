import random

print("Juego de adivinanza (1 al 20)")
secreto = random.randint(1, 20)

intentos = 0
adivinado = False

while not adivinado:
    entrada = input("Adivina el número (1-20): ").strip()

    try:
        numero = int(entrada)
    except ValueError:
        print("Por favor, escribe un número entero.")
        continue

    if numero < 1 or numero > 20:
        print("El número debe estar entre 1 y 20.")
        continue

    intentos += 1

    if numero < secreto:
        print("Más alto.")
    elif numero > secreto:
        print("Más bajo.")
    else:
        adivinado = True
        print(f"¡Correcto! Era {secreto}. Intentos: {intentos}")
