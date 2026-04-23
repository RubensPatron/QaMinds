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
import json
from typing import Dict, List, Optional


class Tarea:
    """Clase que representa una tarea individual"""

    def __init__(self, titulo: str, descripcion: str = "", prioridad: str = "normal"):
        self.id = self._generar_id()
        self.titulo = titulo
        self.descripcion = descripcion
        self.prioridad = prioridad  # alta, normal, baja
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

    def __str__(self) -> str:
        estado = "✅" if self.completada else "❌"
        return f"[{self.id}] {estado} {self.titulo} ({self.prioridad})"

    def to_dict(self) -> Dict:
        """Convierte la tarea a diccionario para serialización"""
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
    def from_dict(cls, datos: Dict) -> "Tarea":
        """Crea una instancia de Tarea desde un diccionario"""
        tarea = cls(datos["titulo"], datos["descripcion"], datos["prioridad"])
        tarea.id = datos["id"]
        tarea.completada = datos["completada"]
        tarea.fecha_creacion = datetime.datetime.fromisoformat(datos["fecha_creacion"])
        if datos["fecha_completada"]:
            tarea.fecha_completada = datetime.datetime.fromisoformat(
                datos["fecha_completada"]
            )
        return tarea


class GestorTareas:
    """Clase principal para gestionar el conjunto de tareas"""

    def __init__(self, archivo_datos: str = "tareas.json"):
        self.tareas: List[Tarea] = []
        self.archivo_datos = archivo_datos
        self.cargar_tareas()

    def agregar_tarea(
        self, titulo: str, descripcion: str = "", prioridad: str = "normal"
    ) -> Tarea:
        """Agrega una nueva tarea"""
        # Validaciones
        if not titulo.strip():
            raise ValueError("El título de la tarea no puede estar vacío")

        prioridades_validas = ["alta", "normal", "baja"]
        if prioridad not in prioridades_validas:
            raise ValueError(f"Prioridad debe ser una de: {prioridades_validas}")

        # Crear la tarea
        nueva_tarea = Tarea(titulo.strip(), descripcion.strip(), prioridad)

        # Agregarla a la lista
        self.tareas.append(nueva_tarea)

        # Guardar cambios
        self.guardar_tareas()

        print(f"✅ Tarea '{titulo}' agregada correctamente")
        return nueva_tarea

    def listar_tareas(self, mostrar_completadas: bool = True) -> List[Tarea]:
        """Lista las tareas, opcionalmente filtrando completadas"""
        tareas_filtradas = self.tareas

        # Filtrar completadas si es necesario
        if not mostrar_completadas:
            tareas_filtradas = [t for t in self.tareas if not t.completada]

        # Ordenar por prioridad (alta -> normal -> baja) y fecha
        orden_prioridad = {"alta": 0, "normal": 1, "baja": 2}
        tareas_filtradas.sort(
            key=lambda t: (t.completada, orden_prioridad[t.prioridad], t.fecha_creacion)
        )

        return tareas_filtradas

    def completar_tarea(self, id_tarea: str) -> bool:
        """Marca una tarea como completada"""
        # Buscar tarea por ID
        tarea_encontrada = None
        for tarea in self.tareas:
            if tarea.id == id_tarea:
                tarea_encontrada = tarea
                break

        if not tarea_encontrada:
            print(f"❌ No se encontró tarea con ID: {id_tarea}")
            return False

        if tarea_encontrada.completada:
            print(f"⚠️ La tarea '{tarea_encontrada.titulo}' ya está completada")
            return False

        # Marcar como completada
        tarea_encontrada.completar()

        # Guardar cambios
        self.guardar_tareas()

        print(f"✅ Tarea '{tarea_encontrada.titulo}' marcada como completada")
        return True

    def eliminar_tarea(self, id_tarea: str) -> bool:
        """Elimina una tarea"""
        # Buscar y eliminar tarea
        for i, tarea in enumerate(self.tareas):
            if tarea.id == id_tarea:
                titulo_eliminado = tarea.titulo
                del self.tareas[i]

                # Guardar cambios
                self.guardar_tareas()

                print(f"🗑️ Tarea '{titulo_eliminado}' eliminada correctamente")
                return True

        print(f"❌ No se encontró tarea con ID: {id_tarea}")
        return False

    def buscar_tareas(self, termino: str) -> List[Tarea]:
        """Busca tareas por término en título o descripción"""
        termino = termino.lower().strip()
        if not termino:
            return []

        tareas_encontradas = []
        for tarea in self.tareas:
            titulo_coincide = termino in tarea.titulo.lower()
            descripcion_coincide = termino in tarea.descripcion.lower()

            if titulo_coincide or descripcion_coincide:
                tareas_encontradas.append(tarea)

        return tareas_encontradas

    def guardar_tareas(self):
        """Guarda las tareas en archivo JSON"""
        try:
            with open(self.archivo_datos, "w", encoding="utf-8") as f:
                datos = [tarea.to_dict() for tarea in self.tareas]
                json.dump(datos, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error al guardar: {e}")

    def cargar_tareas(self):
        """Carga las tareas desde archivo JSON"""
        try:
            with open(self.archivo_datos, "r", encoding="utf-8") as f:
                datos = json.load(f)
                # Convertir dictionaries de vuelta a objetos Tarea
                self.tareas = [Tarea.from_dict(tarea_data) for tarea_data in datos]
                print(
                    f"📁 Cargadas {len(self.tareas)} tareas desde {self.archivo_datos}"
                )
        except FileNotFoundError:
            print("📄 Archivo de tareas no encontrado. Comenzando con lista vacía.")
        except Exception as e:
            print(f"❌ Error al cargar: {e}")
            self.tareas = []


def interfaz_usuario():
    """Interfaz de línea de comandos para el gestor de tareas"""
    gestor = GestorTareas()

    print("🎯 ¡Bienvenido al Gestor de Tareas!")

    while True:
        print("\n" + "=" * 50)
        print("📋 GESTOR DE TAREAS")
        print("=" * 50)
        print("1. ➕ Agregar tarea")
        print("2. 📝 Listar tareas")
        print("3. ✅ Completar tarea")
        print("4. 🗑️  Eliminar tarea")
        print("5. 🔍 Buscar tareas")
        print("6. 📊 Estadísticas")
        print("7. 🚪 Salir")
        print("=" * 50)

        try:
            opcion = input("🎯 Elige una opción (1-7): ").strip()

            if opcion == "1":
                # Agregar tarea
                try:
                    titulo = input("📝 Título de la tarea: ").strip()
                    if not titulo:
                        print("❌ El título no puede estar vacío")
                        continue

                    descripcion = input("📋 Descripción (opcional): ").strip()

                    print("🎚️ Prioridad:")
                    print("  1. Alta")
                    print("  2. Normal")
                    print("  3. Baja")

                    prioridad_opcion = input(
                        "Selecciona prioridad (1-3, default: 2): "
                    ).strip()
                    prioridades = {
                        "1": "alta",
                        "2": "normal",
                        "3": "baja",
                        "": "normal",
                    }
                    prioridad = prioridades.get(prioridad_opcion, "normal")

                    gestor.agregar_tarea(titulo, descripcion, prioridad)

                except ValueError as e:
                    print(f"❌ Error: {e}")
                except Exception as e:
                    print(f"❌ Error inesperado: {e}")

            elif opcion == "2":
                # Listar tareas
                mostrar_completadas = (
                    input("📋 Mostrar tareas completadas? (s/N): ").strip().lower()
                )
                incluir_completadas = mostrar_completadas in [
                    "s",
                    "si",
                    "sí",
                    "y",
                    "yes",
                ]

                tareas = gestor.listar_tareas(incluir_completadas)

                if not tareas:
                    print("📋 No hay tareas para mostrar")
                else:
                    print(f"\n📋 Tareas encontradas: {len(tareas)}")
                    print("-" * 80)
                    for i, tarea in enumerate(tareas, 1):
                        estado = "✅" if tarea.completada else "⏳"
                        prioridad_emoji = {"alta": "🔴", "normal": "🟡", "baja": "🟢"}

                        print(
                            f"{i:2d}. {estado} [{tarea.id}] {prioridad_emoji[tarea.prioridad]} {tarea.titulo}"
                        )
                        if tarea.descripcion:
                            print(f"    📝 {tarea.descripcion}")

                        fecha_str = tarea.fecha_creacion.strftime("%d/%m/%Y %H:%M")
                        print(f"    📅 Creada: {fecha_str}")

                        if tarea.completada and tarea.fecha_completada:
                            fecha_comp_str = tarea.fecha_completada.strftime(
                                "%d/%m/%Y %H:%M"
                            )
                            print(f"    ✅ Completada: {fecha_comp_str}")

                        print()

            elif opcion == "3":
                # Completar tarea
                tareas_pendientes = [t for t in gestor.tareas if not t.completada]

                if not tareas_pendientes:
                    print("🎉 ¡No hay tareas pendientes!")
                    continue

                print("\n⏳ Tareas pendientes:")
                for i, tarea in enumerate(tareas_pendientes, 1):
                    prioridad_emoji = {"alta": "🔴", "normal": "🟡", "baja": "🟢"}
                    print(
                        f"{i}. [{tarea.id}] {prioridad_emoji[tarea.prioridad]} {tarea.titulo}"
                    )

                try:
                    seleccion = input(
                        "\n📝 Ingresa el ID de la tarea a completar: "
                    ).strip()
                    gestor.completar_tarea(seleccion)
                except Exception as e:
                    print(f"❌ Error: {e}")

            elif opcion == "4":
                # Eliminar tarea
                if not gestor.tareas:
                    print("📋 No hay tareas para eliminar")
                    continue

                print("\n📋 Todas las tareas:")
                for i, tarea in enumerate(gestor.tareas, 1):
                    estado = "✅" if tarea.completada else "⏳"
                    print(f"{i}. {estado} [{tarea.id}] {tarea.titulo}")

                try:
                    id_tarea = input(
                        "\n🗑️ Ingresa el ID de la tarea a eliminar: "
                    ).strip()
                    confirmacion = (
                        input(f"⚠️ ¿Estás seguro de eliminar la tarea? (s/N): ")
                        .strip()
                        .lower()
                    )

                    if confirmacion in ["s", "si", "sí", "y", "yes"]:
                        gestor.eliminar_tarea(id_tarea)
                    else:
                        print("❌ Eliminación cancelada")

                except Exception as e:
                    print(f"❌ Error: {e}")

            elif opcion == "5":
                # Buscar tareas
                termino = input("🔍 Ingresa el término de búsqueda: ").strip()

                if not termino:
                    print("❌ Término de búsqueda vacío")
                    continue

                tareas_encontradas = gestor.buscar_tareas(termino)

                if not tareas_encontradas:
                    print(f"🔍 No se encontraron tareas con el término: '{termino}'")
                else:
                    print(f"\n🔍 Encontradas {len(tareas_encontradas)} tareas:")
                    print("-" * 60)

                    for i, tarea in enumerate(tareas_encontradas, 1):
                        estado = "✅" if tarea.completada else "⏳"
                        prioridad_emoji = {"alta": "🔴", "normal": "🟡", "baja": "🟢"}

                        print(
                            f"{i}. {estado} [{tarea.id}] {prioridad_emoji[tarea.prioridad]} {tarea.titulo}"
                        )
                        if tarea.descripcion:
                            print(f"   📝 {tarea.descripcion}")
                        print()

            elif opcion == "6":
                # Estadísticas
                total = len(gestor.tareas)
                completadas = len([t for t in gestor.tareas if t.completada])
                pendientes = total - completadas

                por_prioridad = {"alta": 0, "normal": 0, "baja": 0}
                for tarea in gestor.tareas:
                    por_prioridad[tarea.prioridad] += 1

                print("\n📊 ESTADÍSTICAS")
                print("=" * 30)
                print(f"📋 Total de tareas: {total}")
                print(f"✅ Completadas: {completadas}")
                print(f"⏳ Pendientes: {pendientes}")

                if total > 0:
                    porcentaje = (completadas / total) * 100
                    print(f"📈 Progreso: {porcentaje:.1f}%")

                print("\n🎚️ Por prioridad:")
                print(f"🔴 Alta: {por_prioridad['alta']}")
                print(f"🟡 Normal: {por_prioridad['normal']}")
                print(f"🟢 Baja: {por_prioridad['baja']}")

            elif opcion == "7":
                # Salir
                gestor.guardar_tareas()
                print("\n💾 Datos guardados")
                print("👋 ¡Hasta luego! Que tengas un día productivo")
                break

            else:
                print("❌ Opción no válida. Por favor elige una opción del 1 al 7")

        except KeyboardInterrupt:
            print("\n\n⚠️ Interrupción detectada")
            gestor.guardar_tareas()
            print("💾 Datos guardados")
            print("👋 ¡Hasta luego!")
            break
        except Exception as e:
            print(f"❌ Error inesperado: {e}")

        # Pausa para que el usuario pueda leer los mensajes
        if opcion != "7":
            input("\n📥 Presiona Enter para continuar...")


# Ejercicios adicionales que se pueden implementar:
# 1. Agregar categorías a las tareas
# 2. Implementar fechas límite y recordatorios
# 3. Agregar capacidad de adjuntar archivos
# 4. Exportar tareas a CSV o PDF
# 5. Implementar filtros avanzados (por fecha, categoría, etc.)
# 6. Sistema de etiquetas (tags)
# 7. Tareas recurrentes
# 8. Integración con calendario
# 9. Notificaciones del sistema
# 10. Backup automático con historial de versiones

if __name__ == "__main__":
    interfaz_usuario()
