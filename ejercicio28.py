import re


def encontrar_numeros(texto: str) -> list[str]:
    return re.findall(r"\d+", texto)


def email_simple_valido(email: str) -> bool:
    patron = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
    return re.fullmatch(patron, email) is not None


def extraer_hashtags(post: str) -> list[str]:
    return re.findall(r"(?<!\w)#\w+", post)


if __name__ == "__main__":
    texto = "Tengo 2 perros, 15 gatos y 300€."
    print("1) Números:", encontrar_numeros(texto))

    emails = [
        "a@b.com",
        "nombre.apellido+tag@dominio.es",
        "mal@@x.com",
        "sin-dominio@x",
        "@x.com",
    ]
    print("\n2) Validación email simple:")
    for e in emails:
        print(f"- {e}: {email_simple_valido(e)}")

    post = "Hoy #Diario está genial. También #Tiempo y no cuenta abc#fail."
    print("\n3) Hashtags:", extraer_hashtags(post))
