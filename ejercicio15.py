print("1. Lista con enumerate")
lista = ["manzana", "pera", "uva", "mango"]
for i, elemento in enumerate(lista):
    print(f"{i}: {elemento}")

print("\n2. Tabla de multiplicar del 7 con range")
for n in range(1, 11):
    print(f"7 x {n} = {7 * n}")

print("\n3. Diccionario (clave y valor)")
persona = {"nombre": "Ana", "edad": 22, "ciudad": "Madrid"}
for clave, valor in persona.items():
    print(f"{clave}: {valor}")
