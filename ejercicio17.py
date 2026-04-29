numeros = [12, 3, 7, 4, 9, 16, 2, 11]

maximo = max(numeros)
minimo = min(numeros)
suma = sum(numeros)
tamano = len(numeros)
ordenada = sorted(numeros)
pares = list(filter(lambda n: n % 2 == 0, numeros))
cuadrados = list(map(lambda n: n * n, numeros))

print("Lista:", numeros)
print("Máximo:", maximo)
print("Mínimo:", minimo)
print("Suma:", suma)
print("Tamaño:", tamano)
print("Ordenada:", ordenada)
print("Pares:", pares)
print("Cuadrados:", cuadrados)
