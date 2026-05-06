contador = 0  # variable global


def incrementar_global():
    global contador
    contador += 1
    return contador


def intentar_incrementar_sin_global():
    contador = 0  # variable local
    contador += 1
    return contador


if __name__ == "__main__":
    print("Valor inicial del contador global:", contador)

    print("\nIncrementando el global con 'global':")
    print("incrementar_global() ->", incrementar_global())
    print("contador global ahora ->", contador)

    print("\nIntentando incrementar sin 'global' (variable local):")
    print("intentar_incrementar_sin_global() ->", intentar_incrementar_sin_global())
    print("contador global sigue ->", contador)
