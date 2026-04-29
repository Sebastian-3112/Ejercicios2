def leer_float_positivo(mensaje: str) -> float:
    while True:
        try:
            valor = float(input(mensaje).strip().replace(",", "."))
            if valor > 0:
                return valor
            print("El valor debe ser mayor que 0.")
        except ValueError:
            print("Entrada inválida. Escribe un número (por ejemplo 70.5).")


peso = leer_float_positivo("Introduce tu peso en kg: ")
altura = leer_float_positivo("Introduce tu altura en metros: ")

imc = peso / (altura ** 2)

if imc < 18.5:
    clasificacion = "bajo peso"
elif imc < 25:
    clasificacion = "normal"
elif imc < 30:
    clasificacion = "sobrepeso"
else:
    clasificacion = "obeso"

print(f"Tu IMC es {imc:.2f} -> {clasificacion}")
