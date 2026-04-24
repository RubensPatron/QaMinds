"""Checks declarativos del Módulo 07: Appium / Mobile Testing."""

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
    return load_exercise(MODULO_DIR / "ejercicios_appium.py", alias="appium_m07")


def _check_examples_dir() -> None:
    """Verifica que examples dir cumple lo esperado."""
    if not EXAMPLES_DIR.is_dir():
        raise AssertionError("Falta la carpeta `examples/`")
    pys = list(EXAMPLES_DIR.glob("*.py"))
    if len(pys) < 2:
        raise AssertionError(f"`examples/` debería tener ≥ 2 scripts, tiene {len(pys)}")


def _check_simulador_instancia() -> None:
    """Verifica que simulador instancia cumple lo esperado."""
    mod = _mod()
    Sim = assert_attr(mod, "SimuladorAppium")
    Sim()


def _check_ejercicios_instancia() -> None:
    """Verifica que ejercicios instancia cumple lo esperado."""
    mod = _mod()
    E = assert_attr(mod, "EjerciciosAppium")
    E()


def _check_menciona_capabilities() -> None:
    """Las clases Device/App/AppiumCapabilities aparecen como ejemplos."""
    contenido = (MODULO_DIR / "ejercicios_appium.py").read_text(encoding="utf-8")
    for patron in ("DeviceCapabilities", "AppCapabilities", "AppiumConfig"):
        if patron not in contenido:
            raise AssertionError(
                f"El ejercicio debería mencionar `{patron}` como ejemplo de "
                "configuración de capabilities."
            )


def _check_menciona_driver_patterns() -> None:
    """Verifica que menciona driver patterns cumple lo esperado."""
    contenido = (MODULO_DIR / "ejercicios_appium.py").read_text(encoding="utf-8")
    for patron in ("DriverManager", "AppiumConnection"):
        if patron not in contenido:
            raise AssertionError(
                f"El ejercicio debería mencionar `{patron}` "
                "(patrón de gestión de driver/conexión)."
            )


def _check_menciona_page_object() -> None:
    """Verifica que menciona page object cumple lo esperado."""
    po = EXAMPLES_DIR / "page_object_example.py"
    if not po.exists():
        raise AssertionError(
            "Falta `examples/page_object_example.py` (patrón Page Object)"
        )


CHECKS: list[Check] = [
    Check(
        id="existencia.readme",
        title="Existe README.md",
        fn=lambda: _archivo_existe("README.md"),
        category=Category.EXISTENCIA,
        weight=1,
        competencias=["estructura-modulo"],
        hint="Crea README.md en el módulo 07.",
    ),
    Check(
        id="existencia.ejercicio",
        title="Existe ejercicios_appium.py",
        fn=lambda: _archivo_existe("ejercicios_appium.py"),
        category=Category.EXISTENCIA,
        weight=1,
        competencias=["estructura-modulo"],
        hint="Crea `ejercicios_appium.py`.",
    ),
    Check(
        id="appium.examples",
        title="Carpeta examples/ con ≥ 2 scripts",
        fn=_check_examples_dir,
        category=Category.EXISTENCIA,
        weight=2,
        competencias=["appium", "ejemplos"],
        hint=(
            "`examples/` debe incluir basic_mobile_test, gestures_demo, "
            "hybrid_app_test, page_object_example."
        ),
    ),
    Check(
        id="appium.page_object",
        title="examples/page_object_example.py presente",
        fn=_check_menciona_page_object,
        category=Category.COMPETENCIA,
        weight=1,
        competencias=["page-objects", "patrones-diseno"],
        hint="El patrón Page Object es estándar en mobile testing; añádelo como ejemplo.",
    ),
    Check(
        id="appium.simulador_instancia",
        title="SimuladorAppium se instancia",
        fn=_check_simulador_instancia,
        category=Category.FUNCIONALIDAD,
        weight=2,
        competencias=["oop-basica"],
        hint="`SimuladorAppium()` debe construirse sin argumentos.",
    ),
    Check(
        id="appium.ejercicios_instancia",
        title="EjerciciosAppium se instancia",
        fn=_check_ejercicios_instancia,
        category=Category.FUNCIONALIDAD,
        weight=1,
        competencias=["oop-basica"],
        hint="`EjerciciosAppium()` debe construirse sin argumentos.",
    ),
    Check(
        id="appium.capabilities",
        title="Menciona DeviceCapabilities/AppCapabilities/AppiumConfig",
        fn=_check_menciona_capabilities,
        category=Category.COMPETENCIA,
        weight=2,
        competencias=["appium", "capabilities"],
        hint=(
            "El ejercicio debe mostrar ejemplos de capabilities "
            "(DeviceCapabilities, AppCapabilities, AppiumConfig)."
        ),
    ),
    Check(
        id="appium.driver_patterns",
        title="Menciona DriverManager y AppiumConnection",
        fn=_check_menciona_driver_patterns,
        category=Category.COMPETENCIA,
        weight=1,
        competencias=["driver-pattern", "appium"],
        hint="Incluye ejemplos de `DriverManager` y `AppiumConnection`.",
    ),
]
