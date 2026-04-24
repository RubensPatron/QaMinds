"""Checks declarativos del Módulo 03: Pip y paquetes."""

from __future__ import annotations

from pathlib import Path

from evaluador import Category, Check
from evaluador.helpers import assert_attr, load_exercise

MODULO_DIR = Path(__file__).resolve().parent


def _archivo_existe(nombre: str) -> None:
    """Lanza AssertionError si el archivo {arg} no existe en el modulo."""
    if not (MODULO_DIR / nombre).exists():
        raise AssertionError(f"Falta {nombre} en {MODULO_DIR.name}")


def _mod():
    """Carga el modulo del ejercicio (lazy import via load_exercise)."""
    return load_exercise(MODULO_DIR / "ejercicio_pip_practica.py", alias="pip_m03")


def _check_clase_ejercicio() -> None:
    """Verifica que clase ejercicio cumple lo esperado."""
    mod = _mod()
    Ej = assert_attr(mod, "EjercicioPip")
    Ej()


def _check_menciona_pip_install() -> None:
    """Verifica que menciona pip install cumple lo esperado."""
    contenido = (MODULO_DIR / "ejercicio_pip_practica.py").read_text(encoding="utf-8")
    if "pip install" not in contenido:
        raise AssertionError(
            "El ejercicio debe mostrar al menos un comando `pip install`"
        )


def _check_menciona_calculator_ejemplo() -> None:
    """Calculator está embebido como string pedagógica; verificamos texto."""
    contenido = (MODULO_DIR / "ejercicio_pip_practica.py").read_text(encoding="utf-8")
    if "class Calculator" not in contenido:
        raise AssertionError(
            "El ejercicio debería incluir el ejemplo `class Calculator` "
            "(como paquete de muestra para empaquetado)."
        )


def _check_requirements_opcional() -> None:
    """Verifica que requirements opcional cumple lo esperado."""
    req_files = list(MODULO_DIR.glob("requirements*.txt"))
    if not req_files:
        raise AssertionError(
            "Recomendación: agrega un `requirements.txt` de ejemplo en el módulo 03."
        )


CHECKS: list[Check] = [
    Check(
        id="existencia.readme",
        title="Existe README.md",
        fn=lambda: _archivo_existe("README.md"),
        category=Category.EXISTENCIA,
        weight=1,
        competencias=["estructura-modulo"],
        hint="Crea README.md en el módulo 03.",
    ),
    Check(
        id="existencia.ejercicio",
        title="Existe ejercicio_pip_practica.py",
        fn=lambda: _archivo_existe("ejercicio_pip_practica.py"),
        category=Category.EXISTENCIA,
        weight=1,
        competencias=["estructura-modulo"],
        hint="Crea `ejercicio_pip_practica.py`.",
    ),
    Check(
        id="clase.ejercicio_pip",
        title="EjercicioPip se instancia",
        fn=_check_clase_ejercicio,
        category=Category.FUNCIONALIDAD,
        weight=2,
        competencias=["oop-basica"],
        hint="`EjercicioPip()` debe construirse sin argumentos.",
    ),
    Check(
        id="pip.menciona_install",
        title="Archivo documenta comandos `pip install`",
        fn=_check_menciona_pip_install,
        category=Category.COMPETENCIA,
        weight=1,
        competencias=["pip", "instalacion-paquetes"],
        hint="Incluye ejemplos con `pip install` en el contenido del ejercicio.",
    ),
    Check(
        id="pip.ejemplo_calculator",
        title="Ejemplo 'class Calculator' presente como paquete demo",
        fn=_check_menciona_calculator_ejemplo,
        category=Category.COMPETENCIA,
        weight=2,
        competencias=["empaquetado", "pip"],
        hint=("El módulo debe mostrar una `class Calculator` como paquete de ejemplo."),
    ),
    Check(
        id="requirements.recomendacion",
        title="Hay al menos un requirements*.txt (recomendado)",
        fn=_check_requirements_opcional,
        category=Category.EXISTENCIA,
        weight=1,
        competencias=["pip", "requirements"],
        hint="Agrega `requirements.txt` con paquetes de ejemplo (requests, rich).",
    ),
]
