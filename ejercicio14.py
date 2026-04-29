alumnos = {
    "Sebas": {"Matemáticas": 8.5, "Lengua": 7.0, "Historia": 9.0},
    "Jorge": {"Matemáticas": 6.0, "Lengua": 8.0, "Historia": 7.5},
    "Juan": {"Matemáticas": 9.5, "Lengua": 9.0, "Historia": 8.5},
}

print("=== Notas por alumno ===")
for nombre, notas in alumnos.items():
    print(f"{nombre}: {notas}")

promedios = {nombre: sum(notas.values()) / len(notas) for nombre, notas in alumnos.items()}

print("\n=== Promedio de cada alumno ===")
for nombre, promedio in promedios.items():
    print(f"{nombre}: {promedio:.2f}")
