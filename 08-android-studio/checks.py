"""Checks declarativos del Módulo 08: Android Studio."""

from __future__ import annotations

from pathlib import Path

from evaluador import Category, Check
from evaluador.helpers import assert_attr, load_exercise

MODULO_DIR = Path(__file__).resolve().parent
EXAMPLES_DIR = MODULO_DIR / "examples"


def _archivo_existe(nombre: str) -> None:
    """Lanza AssertionError si el archivo {arg} no existe en el modulo."""
    if not (MODULO_DIR / nombre).exists():
        raise AssertionError(f"Falta {nombre} en {MODULO_DIR.name}")


def _mod():
    """Carga el modulo del ejercicio (lazy import via load_exercise)."""
    return load_exercise(
        MODULO_DIR / "ejercicios_android_studio.py", alias="android_m08"
    )


def _check_examples_dir() -> None:
    """Verifica que examples dir cumple lo esperado."""
    if not EXAMPLES_DIR.is_dir():
        raise AssertionError("Falta la carpeta `examples/`")
    pys = list(EXAMPLES_DIR.glob("*.py"))
    if len(pys) < 2:
        raise AssertionError(f"`examples/` debería tener ≥ 2 scripts, tiene {len(pys)}")


def _check_clases() -> None:
    """Verifica que clases cumple lo esperado."""
    mod = _mod()
    for nombre in ("SimuladorAndroidStudio", "EjerciciosAndroidStudio"):
        assert_attr(mod, nombre)


def _check_simulador_instancia() -> None:
    """Verifica que simulador instancia cumple lo esperado."""
    mod = _mod()
    S = assert_attr(mod, "SimuladorAndroidStudio")
    S()


def _check_ejercicios_instancia() -> None:
    """Verifica que ejercicios instancia cumple lo esperado."""
    mod = _mod()
    E = assert_attr(mod, "EjerciciosAndroidStudio")
    E()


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
        hint="Crea README.md en el módulo 08.",
    ),
    Check(
        id="existencia.ejercicio",
        title="Existe ejercicios_android_studio.py",
        fn=lambda: _archivo_existe("ejercicios_android_studio.py"),
        category=Category.EXISTENCIA,
        weight=1,
        competencias=["estructura-modulo"],
        hint="Crea `ejercicios_android_studio.py`.",
    ),
    Check(
        id="android.examples",
        title="Carpeta examples/ con ≥ 2 scripts",
        fn=_check_examples_dir,
        category=Category.EXISTENCIA,
        weight=2,
        competencias=["android-studio", "ejemplos"],
        hint=(
            "`examples/` debería incluir android-studio-setup, avd-manager-demo, "
            "device-debugging, ui-testing-integration."
        ),
    ),
    Check(
        id="android.clases",
        title="Clases SimuladorAndroidStudio y EjerciciosAndroidStudio",
        fn=_check_clases,
        category=Category.FUNCIONALIDAD,
        weight=2,
        competencias=["oop-basica"],
        hint="Define ambas clases en el módulo 08.",
    ),
    Check(
        id="android.simulador_instancia",
        title="SimuladorAndroidStudio se instancia",
        fn=_check_simulador_instancia,
        category=Category.FUNCIONALIDAD,
        weight=1,
        competencias=["oop-basica"],
        hint="`SimuladorAndroidStudio()` debe construirse sin argumentos.",
    ),
    Check(
        id="android.ejercicios_instancia",
        title="EjerciciosAndroidStudio se instancia",
        fn=_check_ejercicios_instancia,
        category=Category.FUNCIONALIDAD,
        weight=1,
        competencias=["oop-basica"],
        hint="`EjerciciosAndroidStudio()` debe construirse sin argumentos.",
    ),
    Check(
        id="android.main",
        title="Función main() definida y callable",
        fn=_check_main_callable,
        category=Category.EXISTENCIA,
        weight=1,
        competencias=["estructura-script"],
        hint="Define `def main():` como entry-point del módulo.",
    ),
]
