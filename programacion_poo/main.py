# Punto de entrada del sistema de gestión de mascotas con POO
from mascota import Mascota


def main() -> None:
    """Crea objetos Mascota y ejecuta sus métodos."""
    print("=== Sistema de Gestión de Mascotas (POO) ===\n")

    # Creación de objetos (instancias) de la clase Mascota
    mascota_1 = Mascota(nombre="Max", especie="Perro", edad=3)
    mascota_2 = Mascota(nombre="Luna", especie="Gato", edad=2)
    mascota_3 = Mascota(nombre="Kiwi", especie="Ave", edad=1)

    mascotas = [mascota_1, mascota_2, mascota_3]

    # Ejecución de métodos en cada objeto
    for mascota in mascotas:
        mascota.mostrar_informacion()
        mascota.hacer_sonido()
        print("-" * 45)


if __name__ == "__main__":
    main()