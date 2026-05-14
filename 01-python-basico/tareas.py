"""
Ejercicio 2: Gestor de Tareas
=============================

Un sistema para gestionar tareas con programación orientada a objetos.

Objetivos:
- Clases y objetos
- Métodos y propiedades
- Estructuras de datos (listas, diccionarios)
- Persistencia básica (archivos JSON)
"""

import datetime

class Tarea:
    """
    1. Crear una clase Tarea con las siguientes propiedades:
        - id (int) identificador único de la tarea
        - titulo (string)
        - descripcion (string)
        - prioridad (string: "baja", "media", "alta")
        - completada (boolean) False por defecto
        - fecha_creacion (datetime) fecha actual por defecto
        - fecha_completada (datetime, opcional) None por defecto
    """

    def __init__(self, titulo: str, descripcion: str = "", prioridad: str = "media"):
        self.id = self._generar_id()
        self.titulo = titulo
        self.descripcion = descripcion
        self.prioridad = prioridad
        self.completada = False
        self.fecha_creacion = datetime.datetime.now()
        self.fecha_completada = None

    def _generar_id(self) -> str:
        """Genera un ID único para la tarea"""
        import uuid
        return str(uuid.uuid4())[:8]

    def completar(self):
        """Marca la tarea como completada"""
        self.completada = True
        self.fecha_completada = datetime.datetime.now()
