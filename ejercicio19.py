"""
Ejercicios con lambda:
1) Ordenar una lista de tuplas por el segundo elemento
2) Crear una funcion que aplique descuento
3) Filtrar palabras con mas de 5 letras
"""


tuplas = [("Ana", 3), ("Luis", 1), ("Marta", 2), ("Juan", 5), ("Sofia", 4)]
ordenadas = sorted(tuplas, key=lambda t: t[1])
print("1) Tuplas ordenadas por el segundo elemento:", ordenadas)


descuento = lambda porcentaje: (lambda precio: precio * (1 - porcentaje / 100))

aplicar_15 = descuento(15)
precio_original = 200
precio_con_descuento = aplicar_15(precio_original)
print(f"2) {precio_original} con 15% de descuento -> {precio_con_descuento}")


palabras = ["casa", "computadora", "sol", "mariposa", "perro", "elefante", "python"]
largas = list(filter(lambda p: len(p) > 5, palabras))
print("3) Palabras con mas de 5 letras:", largas)
