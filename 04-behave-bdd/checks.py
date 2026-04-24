"""Checks declarativos del Módulo 04: Behave (BDD)."""

from __future__ import annotations

from pathlib import Path

from evaluador import Category, Check
from evaluador.helpers import assert_attr, load_exercise

MODULO_DIR = Path(__file__).resolve().parent
FEATURES_DIR = MODULO_DIR / "features"


def _archivo_existe(nombre: str) -> None:
    """Lanza AssertionError si el archivo {arg} no existe en el modulo."""
    if not (MODULO_DIR / nombre).exists():
        raise AssertionError(f"Falta {nombre} en {MODULO_DIR.name}")


def _check_features_dir() -> None:
    """Verifica que features dir cumple lo esperado."""
    if not FEATURES_DIR.is_dir():
        raise AssertionError("Falta la carpeta `features/`")


def _check_al_menos_un_feature() -> None:
    """Verifica que al menos un feature cumple lo esperado."""
    features = list(FEATURES_DIR.glob("*.feature"))
    if not features:
        raise AssertionError("`features/` debe contener al menos un archivo .feature")


def _check_feature_gherkin_valido() -> None:
    """Verifica que feature gherkin valido cumple lo esperado."""
    features = list(FEATURES_DIR.glob("*.feature"))
    if not features:
        raise AssertionError("No hay archivos .feature para validar")
    contenido = features[0].read_text(encoding="utf-8")
    if not any(p in contenido for p in ("Feature:", "Característica:")):
        raise AssertionError(
            f"{features[0].name} debe declarar `Feature:` (o `Característica:`)"
        )
    if "Scenario" not in contenido and "Escenario" not in contenido:
        raise AssertionError(f"{features[0].name} debe tener al menos un `Scenario:`")


def _check_environment_py() -> None:
    """Verifica que environment py cumple lo esperado."""
    env = FEATURES_DIR / "environment.py"
    if not env.exists():
        raise AssertionError("Falta `features/environment.py` (hooks de Behave)")
    contenido = env.read_text(encoding="utf-8")
    if "def before_all" not in contenido and "def before_scenario" not in contenido:
        raise AssertionError(
            "`environment.py` debe definir al menos `before_all` o `before_scenario`"
        )


def _check_steps_dir() -> None:
    """Verifica que steps dir cumple lo esperado."""
    steps = FEATURES_DIR / "steps"
    if not steps.is_dir():
        raise AssertionError("Falta `features/steps/`")
    if not list(steps.glob("*.py")):
        raise AssertionError("`features/steps/` debe tener al menos un .py de steps")


def _check_clase_data_driven() -> None:
    """Verifica que clase data driven cumple lo esperado."""
    mod = load_exercise(MODULO_DIR / "ejercicio_data_driven.py", alias="dd_m04")
    DD = assert_attr(mod, "DataDrivenTestSystem")
    DD()


def _check_menciona_ecommerce() -> None:
    """EcommerceSystem aparece como ejemplo pedagógico; verificamos texto."""
    contenido = (MODULO_DIR / "ejercicio_data_driven.py").read_text(encoding="utf-8")
    if "class EcommerceSystem" not in contenido:
        raise AssertionError(
            "El ejercicio debería incluir el ejemplo `class EcommerceSystem` "
            "para demostrar data-driven testing en un dominio realista."
        )


CHECKS: list[Check] = [
    Check(
        id="existencia.readme",
        title="Existe README.md",
        fn=lambda: _archivo_existe("README.md"),
        category=Category.EXISTENCIA,
        weight=1,
        competencias=["estructura-modulo"],
        hint="Crea README.md en el módulo 04.",
    ),
    Check(
        id="existencia.ejercicio",
        title="Existe ejercicio_data_driven.py",
        fn=lambda: _archivo_existe("ejercicio_data_driven.py"),
        category=Category.EXISTENCIA,
        weight=1,
        competencias=["estructura-modulo"],
        hint="Crea `ejercicio_data_driven.py`.",
    ),
    Check(
        id="behave.features_dir",
        title="Carpeta features/ existe",
        fn=_check_features_dir,
        category=Category.EXISTENCIA,
        weight=2,
        competencias=["bdd", "behave", "estructura-proyecto"],
        hint="Crea la carpeta `features/`.",
    ),
    Check(
        id="behave.feature_file",
        title="Hay al menos un archivo .feature",
        fn=_check_al_menos_un_feature,
        category=Category.EXISTENCIA,
        weight=2,
        competencias=["bdd", "gherkin"],
        hint="Agrega por ejemplo `features/calculadora.feature`.",
    ),
    Check(
        id="behave.gherkin_valido",
        title="El .feature tiene Feature: y Scenario:",
        fn=_check_feature_gherkin_valido,
        category=Category.FUNCIONALIDAD,
        weight=2,
        competencias=["gherkin", "bdd"],
        hint="Todo archivo Gherkin necesita `Feature:` y al menos un `Scenario:`.",
    ),
    Check(
        id="behave.environment",
        title="features/environment.py con hooks",
        fn=_check_environment_py,
        category=Category.FUNCIONALIDAD,
        weight=2,
        competencias=["behave", "hooks"],
        hint="`environment.py` debe definir `before_all(context)` o `before_scenario`.",
    ),
    Check(
        id="behave.steps_dir",
        title="features/steps/ con step definitions",
        fn=_check_steps_dir,
        category=Category.EXISTENCIA,
        weight=2,
        competencias=["behave", "step-definitions"],
        hint="La carpeta `features/steps/` debe tener al menos un archivo .py.",
    ),
    Check(
        id="clase.data_driven",
        title="DataDrivenTestSystem se instancia",
        fn=_check_clase_data_driven,
        category=Category.FUNCIONALIDAD,
        weight=1,
        competencias=["oop-basica", "data-driven-testing"],
        hint="`DataDrivenTestSystem()` debe construirse sin argumentos.",
    ),
    Check(
        id="ejemplo.ecommerce",
        title="El archivo menciona 'class EcommerceSystem' como ejemplo",
        fn=_check_menciona_ecommerce,
        category=Category.COMPETENCIA,
        weight=1,
        competencias=["data-driven-testing", "ejemplos"],
        hint="Incluye `class EcommerceSystem` como ejemplo de dominio realista.",
    ),
]
