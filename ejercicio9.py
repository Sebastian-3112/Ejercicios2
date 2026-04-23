nombre_completo = input("Introduce tu nombre completo: ").strip()

partes = nombre_completo.split()
nombre_normalizado = " ".join(partes)

nombre_titulo = nombre_normalizado.title()
iniciales = "".join(p[0].upper() for p in partes)
nombre_invertido = nombre_normalizado[::-1]
caracteres_sin_espacios = len("".join(partes))

print("Nombre en título:", nombre_titulo)
print("Iniciales:", iniciales)
print("Nombre invertido:", nombre_invertido)
print("Cantidad de caracteres (sin espacios):", caracteres_sin_espacios)
