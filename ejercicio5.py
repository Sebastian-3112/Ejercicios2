edad = int(input("Introduce tu edad: "))

if edad > 18:
    print("Eres mayor de edad.")
elif edad == 18:
    print("Tienes exactamente 18 años.")
elif edad < 16:
    print("Eres menor de 16.")
else:
    print("Eres menor de edad.")
