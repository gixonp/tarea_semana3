# Comparación entre Programación Tradicional y Programación Orientada a Objetos en Python

**Estudiante:** Gixon Alfredo Pinargote Sanchez

## Descripción de los programas desarrollados

Este repositorio contiene dos implementaciones en Python de un sistema básico para gestionar información de mascotas (nombre, especie y edad):

1. **Programación Tradicional (`programacion_tradicional/tradicional.py`):** Resuelve el registro por teclado y la visualización de datos mediante funciones y un diccionario, sin utilizar clases ni objetos.
2. **Programación Orientada a Objetos (`programacion_poo/mascota.py` y `programacion_poo/main.py`):** Modela la entidad `Mascota` mediante una clase con atributos (`nombre`, `especie`, `edad`) y métodos (`mostrar_informacion()` y `hacer_sonido()`), instanciando objetos en `main.py`.

## Reflexión sobre las diferencias encontradas

- **Organización del código:** La programación tradicional agrupa la lógica en funciones que reciben y retornan datos, mientras que la POO encapsula tanto los datos (atributos) como los comportamientos (métodos) dentro de una clase, separando la definición del modelo (`mascota.py`) de su ejecución (`main.py`).
- **Mantenimiento y escalabilidad:** En programas pequeños, el enfoque tradicional es directo y rápido de escribir. Sin embargo, al crecer el sistema o manejar múltiples entidades con comportamientos propios, la POO facilita la reutilización, el orden y la extensión del código mediante objetos y abstracción.