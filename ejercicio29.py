import re

PASSWORD_REGEX = re.compile(
    r"^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[^A-Za-z0-9]).{8,}$"
)


def es_password_valida(password: str) -> bool:
    return bool(PASSWORD_REGEX.fullmatch(password))


def main() -> None:
    password = input("Introduce una contraseña: ")
    if es_password_valida(password):
        print("Contraseña válida.")
    else:
        print(
            "Contraseña inválida. Requisitos: mínimo 8 caracteres, al menos 1 mayúscula, "
            "1 minúscula, 1 número y 1 carácter especial."
        )


if __name__ == "__main__":
    main()
