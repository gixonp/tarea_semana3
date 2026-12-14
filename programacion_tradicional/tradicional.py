def registrar_mascota() -> dict:
    """Solicita los datos de una mascota por teclado y los retorna en un diccionario."""
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie de la mascota (ej. Perro, Gato, Ave): ").strip()

    # Validación simple para asegurar que la edad sea un número entero no negativo
    while True:
        edad_texto = input("Ingrese la edad de la mascota (en años): ").strip()
        try:
            edad = int(edad_texto)
            if edad < 0:
                print("La edad no puede ser negativa. Intente nuevamente.")
                continue
            break
        except ValueError:
            print("Entrada inválida. Por favor ingrese un número entero para la edad.")

    # Se almacena la información en una estructura básica (diccionario)
    mascota = {
        "nombre": nombre,
        "especie": especie,
        "edad": edad,
    }
    return mascota


def mostrar_informacion(mascota: dict) -> None:
    """Muestra en consola la información registrada de la mascota de forma organizada."""
    print("\n--- Información de la Mascota Registrada ---")
    print(f"Nombre  : {mascota['nombre']}")
    print(f"Especie : {mascota['especie']}")
    print(f"Edad    : {mascota['edad']} {'año' if mascota['edad'] == 1 else 'años'}")
    print("--------------------------------------------\n")


def main() -> None:
    """Función principal que coordina el registro y la visualización."""
    print("=== Registro de Mascota (Programación Tradicional) ===")
    datos_mascota = registrar_mascota()
    mostrar_informacion(datos_mascota)


if __name__ == "__main__":
    main()