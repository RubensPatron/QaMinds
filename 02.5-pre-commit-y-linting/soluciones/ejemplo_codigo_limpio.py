"""Solución de referencia: código que pasa todos los linters del módulo.

Este archivo existe para servir como **ejemplo canónico** de cómo se
ve código Python que pasa sin warnings los hooks del módulo 02.5:

- ``black`` (formateo, line-length=88).
- ``isort`` (profile=black).
- ``flake8`` (max-line-length=88, ``extend-ignore=E203,W503``).
- ``pylint`` (``--rcfile=.pylintrc`` del repo).
- ``bandit`` (``-ll``, ignora asserts en tests).
- ``mypy`` con ``--strict`` sobre funciones públicas.

Reglas usadas:

1. **Imports ordenados**: stdlib, third-party, local (tres bloques
   separados por línea en blanco); alfabéticos dentro de cada bloque.
2. **Docstring primero** (PEP 257, hook ``check-docstring-is-first``).
3. **Type hints** en toda función pública (PEP 484).
4. **No prints a stdout** en librerías — usamos ``logging``.
5. **Sin ``except Exception`` genérico** — usamos ``except (A, B)``
   específicos para satisfacer a pylint ``overgeneral-exceptions``.
"""

from __future__ import annotations

import json
import logging
from dataclasses import dataclass
from pathlib import Path

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class Configuracion:
    """Configuración inmutable leída desde disco."""

    nombre: str
    version: str
    debug: bool = False


def cargar_configuracion(ruta: Path) -> Configuracion:
    """Lee ``ruta`` (JSON) y retorna una ``Configuracion`` validada.

    Parameters
    ----------
    ruta:
        Archivo JSON con al menos las claves ``nombre`` y ``version``.

    Raises
    ------
    FileNotFoundError
        Si ``ruta`` no existe.
    ValueError
        Si el JSON es inválido o faltan campos obligatorios.
    """
    if not ruta.exists():
        raise FileNotFoundError(f"No existe: {ruta}")
    try:
        datos = json.loads(ruta.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"JSON inválido en {ruta}: {exc}") from exc

    for campo in ("nombre", "version"):
        if campo not in datos:
            raise ValueError(f"Falta campo obligatorio: {campo}")

    return Configuracion(
        nombre=str(datos["nombre"]),
        version=str(datos["version"]),
        debug=bool(datos.get("debug", False)),
    )


def main() -> int:
    """Punto de entrada del ejemplo. Retorna el exit code."""
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    ejemplo = Path(__file__).with_suffix(".json")
    if not ejemplo.exists():
        logger.warning("No hay %s — nada que hacer.", ejemplo)
        return 0
    cfg = cargar_configuracion(ejemplo)
    logger.info("Cargado: %s v%s (debug=%s)", cfg.nombre, cfg.version, cfg.debug)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
