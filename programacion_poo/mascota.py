# Definición de la clase Mascota - Enfoque de Programación Orientada a Objetos (POO)


class Mascota:
    """Representa una mascota con sus datos básicos y comportamientos."""

    def __init__(self, nombre: str, especie: str, edad: int) -> None:
        """Inicializa los atributos de una instancia de Mascota."""
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self) -> None:
        """Muestra la información de la mascota de manera clara."""
        unidad_edad = "año" if self.edad == 1 else "años"
        print(f"Mascota: {self.nombre} | Especie: {self.especie} | Edad: {self.edad} {unidad_edad}")

    def hacer_sonido(self) -> None:
        """Muestra un sonido característico según la especie registrada (abstracción)."""
        especie_normalizada = self.especie.strip().lower()

        if especie_normalizada in ("perro", "canino"):
            sonido = "¡Guau, guau!"
        elif especie_normalizada in ("gato", "felino"):
            sonido = "¡Miau!"
        elif especie_normalizada in ("ave", "pájaro", "loro"):
            sonido = "¡Pío, pío!"
        else:
            sonido = "¡Sonido característico de mascota!"

        print(f"{self.nombre} ({self.especie}) dice: {sonido}")