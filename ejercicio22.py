def main() -> None:
    tareas: list[str] = []

    for i in range(1, 6):
        while True:
            tarea = input(f"Introduce la tarea {i}: ").strip()
            if tarea:
                tareas.append(tarea)
                break
            print("La tarea no puede estar vacía. Inténtalo de nuevo.")

    with open("tareas.txt", "w", encoding="utf-8") as f:
        for i, tarea in enumerate(tareas, start=1):
            f.write(f"{i}. {tarea}\n")

    print("\nContenido de tareas.txt:")
    with open("tareas.txt", "r", encoding="utf-8") as f:
        print(f.read(), end="")


if __name__ == "__main__":
    main()
