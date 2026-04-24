"""Checks declarativos del Módulo 05: Git básico."""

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
    return load_exercise(MODULO_DIR / "ejercicios_git.py", alias="git_m05")


def _check_simulador_git() -> None:
    """Verifica que simulador git cumple lo esperado."""
    mod = _mod()
    Sim = assert_attr(mod, "SimuladorGit")
    Sim()


def _check_clase_ejercicios() -> None:
    """Verifica que clase ejercicios cumple lo esperado."""
    mod = _mod()
    Ej = assert_attr(mod, "EjerciciosGit")
    Ej()


def _check_main_callable() -> None:
    """Verifica que main callable cumple lo esperado."""
    mod = _mod()
    fn = assert_attr(mod, "main")
    assert callable(fn), "`main` debe ser llamable"


CHECKS: list[Check] = [
    Check(
        id="existencia.readme",
        title="Existe README.md",
        fn=lambda: _archivo_existe("README.md"),
        category=Category.EXISTENCIA,
        weight=1,
        competencias=["estructura-modulo"],
        hint="Crea README.md en el módulo 05.",
    ),
    Check(
        id="existencia.ejercicio",
        title="Existe ejercicios_git.py",
        fn=lambda: _archivo_existe("ejercicios_git.py"),
        category=Category.EXISTENCIA,
        weight=1,
        competencias=["estructura-modulo"],
        hint="Crea `ejercicios_git.py`.",
    ),
    Check(
        id="git.simulador",
        title="SimuladorGit se instancia",
        fn=_check_simulador_git,
        category=Category.FUNCIONALIDAD,
        weight=2,
        competencias=["oop-basica", "git-simulator"],
        hint="`SimuladorGit()` debe construirse sin argumentos.",
    ),
    Check(
        id="git.ejercicios",
        title="EjerciciosGit se instancia",
        fn=_check_clase_ejercicios,
        category=Category.FUNCIONALIDAD,
        weight=2,
        competencias=["oop-basica"],
        hint="`EjerciciosGit()` debe construirse sin argumentos.",
    ),
    Check(
        id="git.main",
        title="Función main() definida y callable",
        fn=_check_main_callable,
        category=Category.EXISTENCIA,
        weight=1,
        competencias=["estructura-script"],
        hint="Define `def main():` como entry-point del módulo.",
    ),
]
