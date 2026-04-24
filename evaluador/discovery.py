"""Descubrimiento de módulos evaluables.

Cada módulo del curso expone sus checks en `<modulo>/checks.py` como:

    from evaluador import Check, Category
    CHECKS: list[Check] = [...]

Este módulo localiza esos archivos y los carga dinámicamente.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from typing import List

from evaluador.core import Check

# Orden canónico de los módulos del curso.
MODULOS_CURSO: list[str] = [
    "01-python-basico",
    "02-ambientes-virtuales",
    "02.5-pre-commit-y-linting",
    "03-pip-y-paquetes",
    "04-behave-bdd",
    "05-git-basico",
    "06-gitlab-cicd",
    "07-appium-mobile-testing",
    "08-android-studio",
]


def root_dir() -> Path:
    """Raíz del workspace (dir padre del paquete evaluador)."""
    return Path(__file__).resolve().parent.parent


def discover_modulos(base: Path | None = None) -> list[str]:
    """Lista los módulos con `checks.py` presente."""
    base = base or root_dir()
    return [m for m in MODULOS_CURSO if (base / m / "checks.py").exists()]


def load_checks(modulo: str, base: Path | None = None) -> List[Check]:
    """Carga la lista `CHECKS` de `<modulo>/checks.py`."""
    base = base or root_dir()
    ruta = base / modulo / "checks.py"
    if not ruta.exists():
        raise FileNotFoundError(f"No existe {ruta}")

    # Insertar el directorio del módulo al sys.path para que `checks.py`
    # pueda importar los archivos de ejercicio vecinos por nombre simple.
    modulo_dir = str(ruta.parent)
    if modulo_dir not in sys.path:
        sys.path.insert(0, modulo_dir)

    spec = importlib.util.spec_from_file_location(f"checks_{modulo}", ruta)
    if spec is None or spec.loader is None:
        raise ImportError(f"No se pudo cargar {ruta}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    checks = getattr(mod, "CHECKS", None)
    if not isinstance(checks, list):
        raise TypeError(
            f"{ruta} debe definir `CHECKS: list[Check]`, "
            f"se encontró {type(checks).__name__}"
        )
    return checks
