def factorial(n: int = 5) -> int:
    if n < 0:
        raise ValueError("El factorial no está definido para números negativos.")
    resultado = 1
    for i in range(2, n + 1):
        resultado *= i
    return resultado


def promedio(*args: float) -> float:
    if not args:
        raise ValueError("Debes pasar al menos un número para calcular el promedio.")
    return sum(args) / len(args)


def imprimir_configuraciones(**kwargs) -> None:
    if not kwargs:
        print("No se recibieron configuraciones.")
        return

    print("Configuraciones:")
    for clave, valor in kwargs.items():
        print(f"- {clave}: {valor}")


if __name__ == "__main__":
    print("Factorial (por defecto):", factorial())
    print("Factorial(6):", factorial(6))

    print("Promedio(10, 20, 30):", promedio(10, 20, 30))

    imprimir_configuraciones(modo="oscuro", idioma="es", reintentos=3, debug=True)
