from __future__ import annotations


def contar_archivo(ruta: str) -> tuple[int, int, int, str, int]:
    """
    Devuelve: (total_lineas, total_palabras, total_caracteres, linea_mas_larga, longitud_linea_mas_larga)
    """
    with open(ruta, "r", encoding="utf-8") as f:
        contenido = f.read()

    
    lineas = contenido.splitlines()
    total_lineas = len(lineas)


    total_palabras = len(contenido.split())

   
    total_caracteres = len(contenido)

    if total_lineas == 0:
        return 0, 0, total_caracteres, "", 0

    linea_mas_larga = max(lineas, key=len)
    longitud_max = len(linea_mas_larga)
    return total_lineas, total_palabras, total_caracteres, linea_mas_larga, longitud_max


def main() -> None:
    ruta = input("Ruta del archivo de texto: ").strip().strip('"')
    try:
        total_lineas, total_palabras, total_caracteres, linea_mas_larga, longitud_max = contar_archivo(ruta)
    except FileNotFoundError:
        print("Error: no se encontró el archivo.")
        return
    except UnicodeDecodeError:
        print("Error: no se pudo leer el archivo (problema de codificación). Prueba con UTF-8.")
        return
    except OSError as e:
        print(f"Error al leer el archivo: {e}")
        return

    print(f"Total de líneas: {total_lineas}")
    print(f"Total de palabras: {total_palabras}")
    print(f"Total de caracteres: {total_caracteres}")

    if total_lineas == 0:
        print("El archivo está vacío; no hay línea más larga.")
    else:
        print(f"Línea más larga ({longitud_max} caracteres):")
        print(linea_mas_larga)


if __name__ == "__main__":
    main()
