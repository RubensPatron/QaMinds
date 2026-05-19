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

    def __init__(self, titulo: str, descripcion: str = "", prioridad: str = ""):
        self.id = self._generar_id()
        self.titulo = titulo
        self.descripcion = descripcion
        self.prioridad = prioridad if prioridad in ["baja", "media", "alta"] else "media"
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

    def __str__(self):
        estado = "Completada" if self.completada else "Pendiente"
        return f"[{self.id}] {self.titulo} - {self.descripcion} (Prioridad: {self.prioridad}) - {estado}"


class GestorTareas:
    """
    2. Crear una clase GestorTareas con las siguientes funcionalidades:
        - Agregar una nueva tarea (crear instancia de tarea con titulo, descripcion y prioridad; y guardarla en una lista)
        - Listar todas las tareas (imprimir todas las tareas, agregar __str__ a la clase tarea)
        - Marcar una tarea como completada (llamar el método completar de la tarea)
    """
    def __init__(self):
        self.tareas = []

    def agregar_tarea(self, titulo: str, descripcion: str = "", prioridad: str = ""):
        """Agrega una nueva tarea al gestor"""
        tarea = Tarea(titulo, descripcion, prioridad)
        self.tareas.append(tarea)
        print("Tarea agregada exitosamente.")

    def listar_tareas(self):
        """Imprime todas las tareas"""
        if self.tareas:
            for tarea in self.tareas:
                print(tarea)
        else:
            print("No hay tareas para mostrar.")

    def completar_tarea(self, id_tarea: str):
        """Marca una tarea como completada por su ID"""
        completada = False

        for tarea in self.tareas:
            if tarea.id == id_tarea:
                tarea.completar()
                completada = True
                print("Tarea marcada como completada.")
                break

        if not completada:
            print("Tarea no encontrada. Por favor verifica el ID e intenta nuevamente.")


def interfaz_usuario():
    """
    3. Crear una interfaz de usuario simple en la consola para interactuar con el gestor de tareas:
        - Mostrar un menú con opciones para agregar tarea, listar tareas, completar tarea y salir.
        - Pedir al usuario que ingrese los datos necesarios para cada acción.
    """
    gestor = GestorTareas()

    while True:
        print("\nGestor de Tareas")
        print("1. Agregar tarea")
        print("2. Listar tareas")
        print("3. Completar tarea")
        print("4. Salir")

        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            titulo = input("Título de la tarea: ")
            descripcion = input("Descripción de la tarea (opcional): ")
            prioridad = input("Prioridad (baja, media, alta): ")
            gestor.agregar_tarea(titulo, descripcion, prioridad)
        elif opcion == "2":
            gestor.listar_tareas()
        elif opcion == "3":
            id_tarea = input("ID de la tarea a completar: ")
            gestor.completar_tarea(id_tarea)
        elif opcion == "4":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida. Por favor selecciona una opción válida.")

if __name__ == "__main__":
    interfaz_usuario()
