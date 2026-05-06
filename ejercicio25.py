import os
import sys


def listar_directorio_actual() -> None:
    print("Archivos y carpetas en el directorio actual:")
    for nombre in os.listdir("."):
        print(f"- {nombre}")


def verificar_existe(ruta: str) -> bool:
    existe = os.path.exists(ruta)
    print(f"\n¿Existe '{ruta}'? {'Sí' if existe else 'No'}")
    return existe


def tamano_archivo(ruta: str) -> int | None:
    if not os.path.isfile(ruta):
        print(f"'{ruta}' no es un archivo (o no existe). No se puede obtener tamaño.")
        return None

    size = os.path.getsize(ruta)
    print(f"Tamaño de '{ruta}': {size} bytes")
    return size


def renombrar_archivo(origen: str, destino: str) -> bool:
    if not os.path.exists(origen):
        print(f"No se puede renombrar: '{origen}' no existe.")
        return False
    if os.path.exists(destino):
        print(f"No se puede renombrar: '{destino}' ya existe.")
        return False
    if not os.path.isfile(origen):
        print(f"No se puede renombrar: '{origen}' no es un archivo.")
        return False

    os.rename(origen, destino)
    print(f"Renombrado: '{origen}' -> '{destino}'")
    return True


def main(argv: list[str]) -> int:
    listar_directorio_actual()

    archivo = argv[1] if len(argv) > 1 else "ejemplo.txt"
    nuevo_nombre = argv[2] if len(argv) > 2 else "ejemplo_renombrado.txt"

    verificar_existe(archivo)
    tamano_archivo(archivo)
    renombrar_archivo(archivo, nuevo_nombre)

    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
