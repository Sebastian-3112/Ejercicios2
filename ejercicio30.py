import re
import sys

EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")

URL_RE = re.compile(
    r"\b(?:(?:https?|ftps?)://|www\.)[^\s<>()\[\]{}'\"`]+",
    re.IGNORECASE,
)

FECHA_RE = re.compile(r"\b(?:0[1-9]|[12]\d|3[01])/(?:0[1-9]|1[0-2])/\d{4}\b")

DINERO_RE = re.compile(
    r"(?<!\w)(?:"
    r"(?:[$€£]|USD|EUR|GBP)\s?\d+(?:[.,]\d{3})*(?:[.,]\d{2})?"
    r"|"
    r"\d+(?:[.,]\d{3})*(?:[.,]\d{2})?\s?(?:[$€£]|USD|EUR|GBP)"
    r")(?!\w)",
    re.IGNORECASE,
)

def leer_texto() -> str:
    """
    Lee texto desde stdin (soporta multilínea).
    En Windows: pega el texto y termina con Ctrl+Z + Enter.
    """
    if hasattr(sys.stdin, "reconfigure"):
        sys.stdin.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    data = sys.stdin.read()
    if data.strip():
        return data
    return input("Introduce el texto: ")


def extraer(texto: str) -> dict[str, list[str]]:
    urls = [u.rstrip(".,;:!?)\"]'") for u in URL_RE.findall(texto)]
    return {
        "emails": EMAIL_RE.findall(texto),
        "urls": urls,
        "fechas": FECHA_RE.findall(texto),
        "valores_monetarios": DINERO_RE.findall(texto),
    }

def main() -> None:
    texto = leer_texto()
    resultados = extraer(texto)

    print("Emails:")
    print(resultados["emails"])
    print("\nURLs:")
    print(resultados["urls"])
    print("\nFechas (dd/mm/aaaa):")
    print(resultados["fechas"])
    print("\nValores monetarios:")
    print(resultados["valores_monetarios"])

if __name__ == "__main__":
    main()
