edad = int(input("Introduce tu edad: "))
tiene_carnet = input("¿Tienes carnet de conducir? (s/n): ").strip().lower()

if tiene_carnet not in ("s", "n"):
    print("Respuesta no válida. Escribe 's' o 'n'.")
else:
    puede_conducir = (tiene_carnet == "s") and (edad >= 18)
    necesita_autorizacion = (tiene_carnet == "s") and (edad < 18)

    if puede_conducir:
        print("Puede conducir: Sí")
        print("Necesita autorización de los padres: No")
    elif necesita_autorizacion:
        print("Puede conducir: Sí")
        print("Necesita autorización de los padres: Sí")
    else:
        print("Puede conducir: No")
        print("Necesita autorización de los padres: No")
