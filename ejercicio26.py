def dividir_numeros(a, b):
    """
    Divide dos números con manejo de errores.

    - Captura ValueError si los valores no son numéricos.
    - Captura ZeroDivisionError si b es 0.
    - Usa else cuando la división es exitosa.
    - Usa finally para ejecutar código siempre.
    """
    try:
        a = float(a)
        b = float(b)
        resultado = a / b
    except ValueError:
        print("Error: debes ingresar valores numéricos.")
        return None
    except ZeroDivisionError:
        print("Error: no se puede dividir entre cero.")
        return None
    else:
        print(f"División exitosa: {a} / {b} = {resultado}")
        return resultado
    finally:
        print("Fin de la operación (finally).")


if __name__ == "__main__":
    x = input("Ingresa el numerador: ")
    y = input("Ingresa el denominador: ")
    dividir_numeros(x, y)
