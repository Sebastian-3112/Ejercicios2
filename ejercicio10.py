numeros = [7, 2, 9, 2, 5, 1, 8, 3, 2]
print("Lista original (desordenada):", numeros)

# copy
copia = numeros.copy()
print("\ncopy():", copia)

# count
cantidad_de_2 = numeros.count(2)
print("\ncount(2):", cantidad_de_2)

# index 
posicion_9 = numeros.index(9)
print("\nindex(9):", posicion_9)

# insert
numeros_insert = numeros.copy()
numeros_insert.insert(2, 99)
print("\ninsert(2, 99):", numeros_insert)

# extend    
numeros_extend = numeros.copy()
numeros_extend.extend([10, 0, 10])
print("\nextend([10, 0, 10]):", numeros_extend)

# sort 
numeros_sort = numeros.copy()
numeros_sort.sort()
print("\nsort():", numeros_sort)

# reverse
numeros_reverse = numeros_sort.copy()
numeros_reverse.reverse()
print("\nreverse() sobre la lista ya ordenada:", numeros_reverse)
