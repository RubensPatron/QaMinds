"""Checks declarativos del Módulo 02.5: Pre-commit y Linting."""

from __future__ import annotations

from pathlib import Path

from evaluador import Category, Check
from evaluador.helpers import assert_attr, load_exercise

MODULO_DIR = Path(__file__).resolve().parent
CONFIGS_DIR = MODULO_DIR / "configuraciones"


def _archivo_existe(nombre: str) -> None:
    if not (MODULO_DIR / nombre).exists():
        raise AssertionError(f"Falta {nombre} en {MODULO_DIR.name}")


def _config_existe(nombre: str) -> None:
    ruta = CONFIGS_DIR / nombre
    if not ruta.exists():
        raise AssertionError(f"Falta configuraciones/{nombre}")


def _check_precommit_yaml_valido() -> None:
    ruta = CONFIGS_DIR / ".pre-commit-config.yaml"
    if not ruta.exists():
        raise AssertionError("Falta configuraciones/.pre-commit-config.yaml")
    contenido = ruta.read_text(encoding="utf-8")
    if "repos:" not in contenido:
        raise AssertionError("`.pre-commit-config.yaml` debe tener `repos:`")
    if "black" not in contenido.lower():
        raise AssertionError("Debe incluir un hook de `black`")


def _check_flake8_sin_duplicados() -> None:
    """Usamos lectura lineal para detectar duplicados educativos en `.flake8`."""
    ruta = CONFIGS_DIR / ".flake8"
    if not ruta.exists():
        raise AssertionError("Falta configuraciones/.flake8")
    vistas: dict[str, int] = {}
    for i, linea in enumerate(ruta.read_text(encoding="utf-8").splitlines(), start=1):
        s = linea.strip()
        if not s or s.startswith(("#", "[", ";")):
            continue
        if "=" not in s:
            continue
        clave = s.split("=", 1)[0].strip()
        if clave in vistas:
            raise AssertionError(
                f"`.flake8` tiene la opción `{clave}` duplicada "
                f"(líneas {vistas[clave]} y {i}); elimina la repetida"
            )
        vistas[clave] = i
    if "flake8" not in ruta.read_text(encoding="utf-8"):
        raise AssertionError("`.flake8` debe tener la sección `[flake8]`")


def _check_clase_ejercicios() -> None:
    mod = load_exercise(MODULO_DIR / "ejercicios_precommit.py", alias="pre_m025")
    Ej = assert_attr(mod, "EjerciciosPreCommit")
    Ej()


def _check_ejemplos_codigo_malo() -> None:
    """El módulo muestra ejemplos de código mal formateado para corregir."""
    contenido = (MODULO_DIR / "ejercicios_precommit.py").read_text(encoding="utf-8")
    for marcador in ("mala_funcion", "funcion_mal_formateada"):
        if marcador not in contenido:
            raise AssertionError(
                f"El ejercicio debería mostrar el ejemplo `{marcador}` "
                f"(código con problemas de estilo para corregir)."
            )


CHECKS: list[Check] = [
    Check(
        id="existencia.readme",
        title="Existe README.md",
        fn=lambda: _archivo_existe("README.md"),
        category=Category.EXISTENCIA,
        weight=1,
        competencias=["estructura-modulo"],
        hint="Crea README.md en el módulo 02.5.",
    ),
    Check(
        id="existencia.ejercicios",
        title="Existe ejercicios_precommit.py",
        fn=lambda: _archivo_existe("ejercicios_precommit.py"),
        category=Category.EXISTENCIA,
        weight=1,
        competencias=["estructura-modulo"],
        hint="Crea ejercicios_precommit.py.",
    ),
    Check(
        id="existencia.configuraciones",
        title="Existe carpeta configuraciones/",
        fn=lambda: _archivo_existe("configuraciones"),
        category=Category.EXISTENCIA,
        weight=1,
        competencias=["estructura-modulo"],
        hint="La carpeta `configuraciones/` debe contener ejemplos de linters.",
    ),
    Check(
        id="config.pre_commit",
        title=".pre-commit-config.yaml con repos y hook de black",
        fn=_check_precommit_yaml_valido,
        category=Category.FUNCIONALIDAD,
        weight=2,
        competencias=["pre-commit", "yaml"],
        hint="El YAML debe declarar `repos:` con al menos un hook (ej. black).",
    ),
    Check(
        id="config.flake8",
        title=".flake8 sin opciones duplicadas y con sección [flake8]",
        fn=_check_flake8_sin_duplicados,
        category=Category.FUNCIONALIDAD,
        weight=2,
        competencias=["flake8", "ini-config"],
        hint=(
            "Elimina opciones repetidas del archivo `.flake8` "
            "(causa DuplicateOptionError al parsearlo)."
        ),
    ),
    Check(
        id="config.mypy",
        title="configuraciones/mypy.ini existe",
        fn=lambda: _config_existe("mypy.ini"),
        category=Category.EXISTENCIA,
        weight=1,
        competencias=["mypy", "type-hints"],
        hint="Agrega `configuraciones/mypy.ini`.",
    ),
    Check(
        id="config.pylintrc",
        title="configuraciones/pylintrc existe",
        fn=lambda: _config_existe("pylintrc"),
        category=Category.EXISTENCIA,
        weight=1,
        competencias=["pylint"],
        hint="Agrega `configuraciones/pylintrc`.",
    ),
    Check(
        id="config.pyproject",
        title="configuraciones/pyproject.toml existe",
        fn=lambda: _config_existe("pyproject.toml"),
        category=Category.EXISTENCIA,
        weight=1,
        competencias=["pyproject-toml", "black", "isort"],
        hint="Agrega `configuraciones/pyproject.toml` con `[tool.black]`.",
    ),
    Check(
        id="clase.ejercicios",
        title="EjerciciosPreCommit se instancia",
        fn=_check_clase_ejercicios,
        category=Category.FUNCIONALIDAD,
        weight=2,
        competencias=["oop-basica"],
        hint="La clase `EjerciciosPreCommit` debe construirse sin argumentos.",
    ),
    Check(
        id="ejercicios.ejemplos_codigo_malo",
        title="Archivo muestra ejemplos 'mala_funcion' y 'funcion_mal_formateada'",
        fn=_check_ejemplos_codigo_malo,
        category=Category.COMPETENCIA,
        weight=2,
        competencias=["clean-code", "refactor"],
        hint="Debe mostrar código con problemas de estilo para que el estudiante practique corregir.",
    ),
]
