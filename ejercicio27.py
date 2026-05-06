class EdadInvalidaError(ValueError):
    pass


def validar_edad(edad: int) -> int:
    if not isinstance(edad, int):
        raise EdadInvalidaError("La edad debe ser un entero.")
    if edad < 0 or edad > 150:
        raise EdadInvalidaError("La edad debe estar entre 0 y 150.")
    return edad


if __name__ == "__main__":
    try:
        edad_usuario = int(input("Ingresa tu edad: "))
        validar_edad(edad_usuario)
        print("Registro válido. Edad aceptada.")
    except EdadInvalidaError as e:
        print(f"Error de registro: {e}")
    except ValueError:
        print("Error: debes ingresar un número entero.")
