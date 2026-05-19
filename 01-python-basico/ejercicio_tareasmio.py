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
# 1. Crear una clase Tarea con las siguientes propiedades:
#    - id (int) identificador único de la tarea
#    - titulo (string)
#    - descripcion (string)
#    - prioridad (string: "baja", "media", "alta")
#    - completada (boolean) False por defecto
#    - fecha_creacion (datetime) fecha actual por defecto
#    - fecha_completada (datetime, opcional) None por defecto

import json
import datetime
from typing import Dict, List, Optional


class Tarea:
    """Representa una tarea individual dentro del sistema."""

    def __init__(self, id: int, titulo: str, descripcion: str, prioridad: str):
        """Crea una tarea nueva validando y normalizando la prioridad."""
        # Solo permitimos estas prioridades para mantener datos consistentes.
        prioridades_validas = {"baja", "normal", "alta"}

        # Limpiamos espacios y evitamos diferencias por mayusculas/minusculas.
        prioridad_normalizada = prioridad.strip().lower()

        # Compatibilidad: si el usuario escribe "media", se guarda como "normal".
        if prioridad_normalizada == "media":
            prioridad_normalizada = "normal"

        if prioridad_normalizada not in prioridades_validas:
            raise ValueError(
                f"Prioridad invalida: {prioridad}. Debe ser una de {sorted(prioridades_validas)}"
            )

        self.id = id
        self.titulo = titulo
        self.descripcion = descripcion
        self.prioridad = prioridad_normalizada
        self.completada = False
        self.fecha_creacion = datetime.datetime.now()
        self.fecha_completada: Optional[datetime.datetime] = None

    def marcar_completada(self):
        """Marca la tarea como completada y registra la fecha."""
        self.completada = True
        self.fecha_completada = datetime.datetime.now()

    def marcar_incompleta(self):
        """Revierte la tarea a pendiente y limpia la fecha de cierre."""
        self.completada = False
        self.fecha_completada = None

    def __str__(self):
        """Representacion amigable para mostrar en consola."""
        estado = "Completada" if self.completada else "Pendiente"
        return f"Tarea {self.id}: {self.titulo} {self.descripcion} [{estado}] - Prioridad: {self.prioridad}"

    def __repr__(self):
        """Representacion tecnica util para depurar en desarrollo."""
        return f"Tarea(id={self.id}, titulo='{self.titulo}', prioridad='{self.prioridad}', completada={self.completada})"

    def to_dict(self) -> Dict:
        """Convierte la tarea a diccionario para poder guardarla en JSON."""
        return {
            "id": self.id,
            "titulo": self.titulo,
            "descripcion": self.descripcion,
            "prioridad": self.prioridad,
            "completada": self.completada,
            "fecha_creacion": self.fecha_creacion.isoformat(),
            "fecha_completada": (
                self.fecha_completada.isoformat() if self.fecha_completada else None
            ),
        }

    @classmethod
    def from_dict(cls, tarea_data: Dict) -> "Tarea":
        """Reconstruye una tarea desde un diccionario leido de JSON."""
        tarea = cls(
            id=int(tarea_data["id"]),
            titulo=tarea_data["titulo"],
            descripcion=tarea_data["descripcion"],
            prioridad=tarea_data["prioridad"],
        )

        # Se restauran los campos que no vienen del constructor.
        tarea.completada = bool(tarea_data["completada"])
        tarea.fecha_creacion = datetime.datetime.fromisoformat(tarea_data["fecha_creacion"])
        fecha_completada = tarea_data.get("fecha_completada")
        if fecha_completada:
            tarea.fecha_completada = datetime.datetime.fromisoformat(fecha_completada)
        return tarea


class GestorTareas:
    """Administra el conjunto de tareas en memoria y en archivo."""

    def __init__(self):
        """Inicializa el contenedor de tareas y el contador de IDs."""
        self.tareas: Dict[int, Tarea] = {}
        self.siguiente_id = 1

    def agregar_tarea(self,titulo: str,descripcion: str = "",prioridad: str = "normal",) -> Tarea:
        """Crea una tarea, la guarda en memoria y devuelve el objeto creado."""
        if not titulo.strip():
            raise ValueError("El titulo no puede estar vacio")

        tarea = Tarea(self.siguiente_id, titulo, descripcion, prioridad)
        self.tareas[self.siguiente_id] = tarea
        self.siguiente_id += 1
        return tarea

    def completar_tarea(self, id_tarea: int) -> bool:
        """Marca una tarea como completada usando su ID."""
        tarea = self.tareas.get(id_tarea)
        if not tarea:
            return False
        if not tarea.completada:
            tarea.marcar_completada()
        return True

    def eliminar_tarea(self, id: int) -> bool:
        """Elimina una tarea por ID. Devuelve True si la elimino."""
        if id in self.tareas:
            del self.tareas[id]
            return True
        return False

    def listar_tareas(self, incluir_completadas: bool = True) -> List[Tarea]:
        """Devuelve tareas ordenadas por estado, prioridad y fecha de creacion."""
        tareas = list(self.tareas.values())
        if not incluir_completadas:
            tareas = [tarea for tarea in tareas if not tarea.completada]

        # Menor numero = mayor prioridad al ordenar.
        orden_prioridad = {"alta": 0, "normal": 1, "baja": 2}
        tareas.sort(
            key=lambda tarea: (
                # Primero pendientes (False), luego completadas (True).
                tarea.completada,
                orden_prioridad[tarea.prioridad],
                tarea.fecha_creacion,
            )
        )
        return tareas

    def buscar_tareas(self, termino: str) -> List[Tarea]:
        """Busca coincidencias de texto en titulo o descripcion."""
        termino = termino.lower().strip()
        if not termino:
            return []

        return [
            tarea
            for tarea in self.tareas.values()
            if termino in tarea.titulo.lower() or termino in tarea.descripcion.lower()
        ]

    def guardar_en_archivo(self, nombre_archivo: str):
        """Guarda todas las tareas en un archivo JSON."""
        with open(nombre_archivo, 'w', encoding='utf-8') as f:
            datos = {id_tarea: tarea.to_dict() for id_tarea, tarea in self.tareas.items()}
            json.dump(datos, f, ensure_ascii=False, indent=2)

    def cargar_desde_archivo(self, nombre_archivo: str):
        """Carga tareas desde JSON y reconstruye los objetos Tarea."""
        try:
            with open(nombre_archivo, 'r', encoding='utf-8') as f:
                datos = json.load(f)

                # Reiniciamos para evitar mezclar datos viejos con nuevos.
                self.tareas = {}
                for id_str, tarea_data in datos.items():
                    tarea_data['id'] = int(id_str)
                    tarea = Tarea.from_dict(tarea_data)
                    self.tareas[tarea.id] = tarea

                # Dejamos el siguiente ID listo para nuevas tareas.
                self.siguiente_id = max(self.tareas.keys()) + 1 if self.tareas else 1
        except FileNotFoundError:
            print("Archivo no encontrado. Se iniciará con una lista vacía.")
        except json.JSONDecodeError:
            print("El archivo JSON esta dañado. Se iniciará con una lista vacía.")
            self.tareas = {}
            self.siguiente_id = 1


def mostrar_tareas(tareas: List[Tarea]) -> None:
    """Imprime una lista de tareas en formato legible para el usuario."""
    if not tareas:
        print("No hay tareas para mostrar.")
        return

    for tarea in tareas:
        print(tarea)


def interfaz_linea_comandos() -> None:
    """Menu interactivo para usar el gestor desde la terminal."""
    gestor = GestorTareas()
    archivo = "tareas.json"

    # Al iniciar, intentamos recuperar datos guardados previamente.
    gestor.cargar_desde_archivo(archivo)

    while True:
        print("\n=== Gestor de Tareas ===")
        print("1. Agregar tarea")
        print("2. Listar tareas")
        print("3. Completar tarea")
        print("4. Eliminar tarea")
        print("5. Buscar tareas")
        print("0. Salir")

        # Leemos la opcion y quitamos espacios extra para evitar errores.
        opcion = input("Selecciona una opcion: ").strip()

        if opcion == "1":
            titulo = input("Titulo: ").strip()
            descripcion = input("Descripcion: ").strip()
            prioridad = input("Prioridad (alta/normal/baja): ").strip().lower() or "normal"
            try:
                tarea = gestor.agregar_tarea(titulo, descripcion, prioridad)
                gestor.guardar_en_archivo(archivo)
                print(f"Tarea creada con ID {tarea.id}")
            except ValueError as error:
                print(f"Error: {error}")

        elif opcion == "2":
            solo_pendientes = input("Mostrar solo pendientes? (s/n): ").strip().lower() == "s"
            tareas = gestor.listar_tareas(incluir_completadas=not solo_pendientes)
            mostrar_tareas(tareas)

        elif opcion == "3":
            try:
                id_tarea = int(input("ID de la tarea a completar: ").strip())
                if gestor.completar_tarea(id_tarea):
                    gestor.guardar_en_archivo(archivo)
                    print("Tarea completada.")
                else:
                    print("No existe una tarea con ese ID.")
            except ValueError:
                print("El ID debe ser un numero entero.")

        elif opcion == "4":
            try:
                id_tarea = int(input("ID de la tarea a eliminar: ").strip())
                if gestor.eliminar_tarea(id_tarea):
                    gestor.guardar_en_archivo(archivo)
                    print("Tarea eliminada.")
                else:
                    print("No existe una tarea con ese ID.")
            except ValueError:
                print("El ID debe ser un numero entero.")

        elif opcion == "5":
            termino = input("Termino de busqueda: ").strip()
            resultados = gestor.buscar_tareas(termino)
            mostrar_tareas(resultados)

        elif opcion == "0":
            # Guardamos al salir para no perder cambios.
            gestor.guardar_en_archivo(archivo)
            print("Cambios guardados. Hasta luego.")
            break

        else:
            print("Opcion invalida. Por favor, selecciona una opcion del menu.")

if __name__ == "__main__":
    interfaz_linea_comandos()
