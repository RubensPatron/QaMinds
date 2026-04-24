"""Checks declarativos del Módulo 06: GitLab CI/CD.

Valida que:
- Existan los archivos pedagógicos y la estructura de `ejemplos/`.
- Los YAML de pipeline tengan la sintaxis básica esperada (stages/jobs).
- Las clases `SimuladorGitLabCI` y `EjerciciosGitLabCI` se instancien.
"""

from __future__ import annotations

from pathlib import Path

from evaluador import Category, Check
from evaluador.helpers import assert_attr, load_exercise

MODULO_DIR = Path(__file__).resolve().parent
EJEMPLOS_DIR = MODULO_DIR / "ejemplos"


def _archivo_existe(nombre: str) -> None:
    """Lanza AssertionError si el archivo {arg} no existe en el modulo."""
    if not (MODULO_DIR / nombre).exists():
        raise AssertionError(f"Falta {nombre} en {MODULO_DIR.name}")


def _mod():
    """Carga el modulo del ejercicio (lazy import via load_exercise)."""
    return load_exercise(MODULO_DIR / "ejercicios_gitlab_ci.py", alias="glci_m06")


def _check_ejemplos_pipelines() -> None:
    """Verifica que ejemplos pipelines cumple lo esperado."""
    if not EJEMPLOS_DIR.is_dir():
        raise AssertionError("Falta la carpeta `ejemplos/` con pipelines de muestra")
    ymls = list(EJEMPLOS_DIR.glob("*.yml"))
    if len(ymls) < 2:
        raise AssertionError(
            f"`ejemplos/` debería tener ≥ 2 pipelines, tiene {len(ymls)}"
        )


def _check_pipeline_basico_valido() -> None:
    """Verifica que pipeline basico valido cumple lo esperado."""
    ruta = EJEMPLOS_DIR / "pipeline-basico.yml"
    if not ruta.exists():
        raise AssertionError("Falta `ejemplos/pipeline-basico.yml`")
    contenido = ruta.read_text(encoding="utf-8")
    if "stages:" not in contenido:
        raise AssertionError(
            "`pipeline-basico.yml` debería declarar `stages:` para enseñar la sintaxis"
        )
    # Un pipeline útil tiene al menos un job (indicado por `script:`)
    if "script:" not in contenido:
        raise AssertionError(
            "`pipeline-basico.yml` debería tener al menos un job con `script:`"
        )


def _check_simulador() -> None:
    """Verifica que simulador cumple lo esperado."""
    mod = _mod()
    S = assert_attr(mod, "SimuladorGitLabCI")
    S()


def _check_ejercicios() -> None:
    """Verifica que ejercicios cumple lo esperado."""
    mod = _mod()
    E = assert_attr(mod, "EjerciciosGitLabCI")
    E()


CHECKS: list[Check] = [
    Check(
        id="existencia.readme",
        title="Existe README.md",
        fn=lambda: _archivo_existe("README.md"),
        category=Category.EXISTENCIA,
        weight=1,
        competencias=["estructura-modulo"],
        hint="Crea README.md en el módulo 06.",
    ),
    Check(
        id="existencia.ejercicio",
        title="Existe ejercicios_gitlab_ci.py",
        fn=lambda: _archivo_existe("ejercicios_gitlab_ci.py"),
        category=Category.EXISTENCIA,
        weight=1,
        competencias=["estructura-modulo"],
        hint="Crea el archivo de ejercicio del módulo 06.",
    ),
    Check(
        id="ejemplos.existen",
        title="Carpeta ejemplos/ con ≥ 2 pipelines",
        fn=_check_ejemplos_pipelines,
        category=Category.EXISTENCIA,
        weight=2,
        competencias=["gitlab-ci", "ejemplos"],
        hint="Agrega pipelines de muestra en `ejemplos/` (ej. basico, docker, multi-env).",
    ),
    Check(
        id="ejemplos.pipeline_basico",
        title="pipeline-basico.yml tiene stages y script",
        fn=_check_pipeline_basico_valido,
        category=Category.FUNCIONALIDAD,
        weight=2,
        competencias=["gitlab-ci", "yaml", "pipelines"],
        hint=(
            "`ejemplos/pipeline-basico.yml` debe declarar `stages:` y al menos "
            "un job con `script:`."
        ),
    ),
    Check(
        id="glci.simulador",
        title="SimuladorGitLabCI se instancia",
        fn=_check_simulador,
        category=Category.FUNCIONALIDAD,
        weight=1,
        competencias=["oop-basica"],
        hint="`SimuladorGitLabCI()` debe construirse sin argumentos.",
    ),
    Check(
        id="glci.ejercicios",
        title="EjerciciosGitLabCI se instancia",
        fn=_check_ejercicios,
        category=Category.FUNCIONALIDAD,
        weight=1,
        competencias=["oop-basica"],
        hint="`EjerciciosGitLabCI()` debe construirse sin argumentos.",
    ),
]
