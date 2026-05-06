from mi_paquete.utils import celsius_a_fahrenheit, fahrenheit_a_celsius


def main() -> None:
    c = 25.0
    f = 77.0

    print(f"{c} C -> {celsius_a_fahrenheit(c)} F")
    print(f"{f} F -> {fahrenheit_a_celsius(f)} C")


if __name__ == "__main__":
    main()
