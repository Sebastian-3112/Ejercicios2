import csv
import sys


if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")


def crear_csv_productos(ruta_csv: str) -> None:
    productos = [
        {"nombre": "Teclado", "precio": 25.99, "cantidad": 12},
        {"nombre": "Ratón", "precio": 15.99, "cantidad": 25},
        {"nombre": "Monitor", "precio": 240.99, "cantidad": 7},
        {"nombre": "USB 64GB", "precio": 14.99, "cantidad": 40},
        {"nombre": "Auriculares", "precio": 54.99, "cantidad": 10},
    ]

    with open(ruta_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["nombre", "precio", "cantidad"])
        writer.writeheader()
        writer.writerows(productos)


def leer_y_calcular_valores(ruta_csv: str) -> list[tuple[str, float]]:
    resultados: list[tuple[str, float]] = []

    with open(ruta_csv, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for fila in reader:
            nombre = (fila.get("nombre") or "").strip()
            precio = float((fila.get("precio") or "0").strip())
            cantidad = int((fila.get("cantidad") or "0").strip())
            valor = precio * cantidad
            resultados.append((nombre, valor))

    return resultados


def main() -> None:
    ruta_csv = "productos.csv"
    crear_csv_productos(ruta_csv)

    valores = leer_y_calcular_valores(ruta_csv)
    total_general = sum(valor for _, valor in valores)

    print(f"CSV creado y leído: {ruta_csv}\n")
    for nombre, valor in valores:
        print(f"{nombre}: {valor:.2f} EUR")
    print(f"\nTotal general en stock: {total_general:.2f} EUR")


if __name__ == "__main__":
    main()
