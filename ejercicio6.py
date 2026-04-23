nota_str = input("Ingresa una nota de 0 a 100: ").strip()

try:
    nota = float(nota_str)
except ValueError:
    print("Entrada inválida. Debes ingresar un número.")
    raise SystemExit(1)

if nota < 0 or nota > 100:
    print("La nota debe estar entre 0 y 100.")
    raise SystemExit(1)

if nota >= 90:
    concepto = "A"
elif nota >= 80:
    concepto = "B"
elif nota >= 70:
    concepto = "C"
elif nota >= 60:
    concepto = "D"
else:
    concepto = "F"

print(f"Concepto: {concepto}")
