"""Solución de referencia: Gestor de tareas (Módulo 01).

Decisiones de diseño:

1. **Enum para prioridad.** En el ejercicio original es un string
   validado manualmente. Usar `Enum` es más explícito, auto-documenta
   los valores permitidos y permite comparaciones de ordenamiento.

2. **UUID para el id.** El ejercicio usa un hash de timestamp+titulo,
   que tiene riesgo de colisión si se agregan dos tareas en el mismo
   segundo. `uuid4()` es la solución idiomática.

3. **Persistencia opt-in.** El gestor recibe un `Path | None`. Con
   None, es completamente en memoria (útil para tests). Con Path,
   persiste en JSON. Esto evita I/O implícito en los constructores,
   que es una fuente común de flakiness en tests.

4. **`to_dict`/`from_dict` explícitos.** Preferibles a depender de
   `__dict__` porque permiten evolucionar el formato serializado sin
   romper instancias en ejecución.

Ejecutar doctests:

    python -m doctest 01-python-basico/soluciones/tareas_solucion.py -v
"""

from __future__ import annotations

import json
import uuid
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Any


class Prioridad(str, Enum):
    ALTA = "alta"
    NORMAL = "normal"
    BAJA = "baja"

    @classmethod
    def desde_str(cls, valor: str) -> "Prioridad":
        try:
            return cls(valor.lower())
        except ValueError as exc:
            raise ValueError(
                f"Prioridad inválida: {valor!r}. Válidas: {[p.value for p in cls]}"
            ) from exc


@dataclass
class Tarea:
    """Tarea individual.

    >>> t = Tarea("Comprar pan")
    >>> t.titulo
    'Comprar pan'
    >>> t.completada
    False
    >>> t.completar()
    >>> t.completada
    True
    """

    titulo: str
    descripcion: str = ""
    prioridad: Prioridad = Prioridad.NORMAL
    completada: bool = False
    id: str = field(default_factory=lambda: uuid.uuid4().hex[:12])

    def completar(self) -> None:
        self.completada = True

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "titulo": self.titulo,
            "descripcion": self.descripcion,
            "prioridad": self.prioridad.value,
            "completada": self.completada,
        }

    @classmethod
    def from_dict(cls, datos: dict[str, Any]) -> "Tarea":
        return cls(
            id=datos["id"],
            titulo=datos["titulo"],
            descripcion=datos.get("descripcion", ""),
            prioridad=Prioridad.desde_str(datos.get("prioridad", "normal")),
            completada=bool(datos.get("completada", False)),
        )


@dataclass
class GestorTareas:
    """Gestor de lista de tareas con persistencia opcional.

    >>> g = GestorTareas()  # en memoria
    >>> t = g.agregar("Estudiar Python", prioridad="alta")
    >>> len(g.tareas)
    1
    >>> g.agregar("Prio inválida", prioridad="urgente")
    Traceback (most recent call last):
        ...
    ValueError: Prioridad inválida: 'urgente'. Válidas: ['alta', 'normal', 'baja']
    """

    archivo: Path | None = None
    tareas: list[Tarea] = field(default_factory=list)

    def __post_init__(self) -> None:
        if self.archivo is not None and self.archivo.exists():
            self._cargar()

    def agregar(
        self,
        titulo: str,
        descripcion: str = "",
        prioridad: str | Prioridad = Prioridad.NORMAL,
    ) -> Tarea:
        if not titulo.strip():
            raise ValueError("El título no puede estar vacío")
        prio = (
            prioridad
            if isinstance(prioridad, Prioridad)
            else Prioridad.desde_str(prioridad)
        )
        tarea = Tarea(
            titulo=titulo.strip(), descripcion=descripcion.strip(), prioridad=prio
        )
        self.tareas.append(tarea)
        self._persistir()
        return tarea

    def completar(self, id_tarea: str) -> bool:
        for t in self.tareas:
            if t.id == id_tarea:
                t.completar()
                self._persistir()
                return True
        return False

    def eliminar(self, id_tarea: str) -> bool:
        antes = len(self.tareas)
        self.tareas = [t for t in self.tareas if t.id != id_tarea]
        if len(self.tareas) < antes:
            self._persistir()
            return True
        return False

    def buscar(self, termino: str) -> list[Tarea]:
        termino = termino.lower()
        return [
            t
            for t in self.tareas
            if termino in t.titulo.lower() or termino in t.descripcion.lower()
        ]

    # --- persistencia (privado) ---

    def _persistir(self) -> None:
        if self.archivo is None:
            return
        self.archivo.write_text(
            json.dumps(
                [t.to_dict() for t in self.tareas], ensure_ascii=False, indent=2
            ),
            encoding="utf-8",
        )

    def _cargar(self) -> None:
        if self.archivo is None or not self.archivo.exists():
            return
        try:
            datos = json.loads(self.archivo.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            self.tareas = []
            return
        self.tareas = [Tarea.from_dict(d) for d in datos]


if __name__ == "__main__":  # pragma: no cover
    import doctest

    doctest.testmod(verbose=True)
