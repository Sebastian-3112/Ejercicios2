config_app = {
    "tema": "oscuro",
    "idioma": "es",
    "auto_guardado": True,
    "timeout_s": 30,
}

config_usuario = {
    "usuario": "sebas",
    "rol": "editor",
    "notificaciones": True,
}

print("=== Diccionario 1: config_app ===")
print("config_app:", config_app)

print("\n--- keys() ---")
print(list(config_app.keys()))

print("\n--- values() ---")
print(list(config_app.values()))

print("\n--- items() ---")
print(list(config_app.items()))

print("\n--- get() (clave existente) ---")
print("tema:", config_app.get("tema"))

print("\n--- get() (clave NO existente, sin valor por defecto) ---")
print("fullscreen:", config_app.get("fullscreen"))

print("\n--- get() (clave NO existente, con valor por defecto) ---")
print("fullscreen:", config_app.get("fullscreen", False))

print("\n--- update() (actualizar y agregar claves) ---")
config_app.update({"timeout_s": 45, "fullscreen": True})
print("config_app tras update:", config_app)

print("\n--- pop() (eliminar y devolver un valor) ---")
valor_eliminado = config_app.pop("auto_guardado")
print("valor eliminado (auto_guardado):", valor_eliminado)
print("config_app tras pop:", config_app)

print("\n=== Diccionario 2: config_usuario ===")
print("config_usuario:", config_usuario)

print("\n--- keys(), values(), items() ---")
print("keys:", list(config_usuario.keys()))
print("values:", list(config_usuario.values()))
print("items:", list(config_usuario.items()))

print("\n--- get() con valor por defecto ---")
print("email (por defecto):", config_usuario.get("email", "no-definido"))

print("\n--- update() ---")
config_usuario.update({"notificaciones": False, "email": "sebas@ejemplo.com"})
print("config_usuario tras update:", config_usuario)

print("\n--- pop() con valor por defecto (si no existe) ---")
telefono = config_usuario.pop("telefono", "sin-teléfono")
print("telefono:", telefono)
print("config_usuario final:", config_usuario)
