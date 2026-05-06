def celsius_a_fahrenheit(celsius: float) -> float:
    return (celsius * 9 / 5) + 32


def fahrenheit_a_celsius(fahrenheit: float) -> float:
    return (fahrenheit - 32) * 5 / 9


# Compatibilidad con un nombre mal escrito en ejercicios anteriores
def farenheit_a_celsius(fahrenheit: float) -> float:  # noqa: D401
    return fahrenheit_a_celsius(fahrenheit)

