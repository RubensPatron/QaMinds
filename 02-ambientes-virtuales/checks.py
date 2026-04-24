"""Checks declarativos del Módulo 02: Ambientes Virtuales.

Este módulo enseña a crear y gestionar ambientes virtuales con `venv`.
Los checks validan que:
- Los archivos pedagógicos existan.
- `GestorAmbientes` se pueda instanciar y exponga los métodos clave.
- Python esté corriendo sobre una versión soportada por el curso (3.12+).
"""

from __future__ import annotations

import sys
from pathlib import Path

from evaluador import Category, Check
from evaluador.helpers import assert_attr, load_exercise

MODULO_DIR = Path(__file__).resolve().parent


def _archivo_existe(nombre: str) -> None:
    """Lanza AssertionError si el archivo {arg} no existe en el modulo."""
    ruta = MODULO_DIR / nombre
    if not ruta.exists():
        raise AssertionError(f"Falta {nombre} en {MODULO_DIR.name}")


def _mod():
    """Carga el modulo del ejercicio (lazy import via load_exercise)."""
    return load_exercise(MODULO_DIR / "ambientes_practica.py", alias="ambientes_m02")


def _check_clase_gestor() -> None:
    """Verifica que clase gestor cumple lo esperado."""
    mod = _mod()
    Gestor = assert_attr(mod, "GestorAmbientes")
    g = Gestor()
    for metodo in (
        "mostrar_info_python",
        "verificar_venv",
        "crear_ambiente_venv",
        "listar_paquetes_ejemplo",
        "crear_requirements_ejemplo",
        "mostrar_buenas_practicas",
    ):
        assert hasattr(g, metodo), f"GestorAmbientes debe tener método `{metodo}`"


def _check_verificar_venv_retorna_bool() -> None:
    """Verifica que verificar venv retorna bool cumple lo esperado."""
    mod = _mod()
    g = mod.GestorAmbientes()
    resultado = g.verificar_venv()
    assert isinstance(
        resultado, bool
    ), f"`verificar_venv()` debe devolver bool, retornó {type(resultado).__name__}"


def _check_funciones_menu() -> None:
    """Verifica que funciones menu cumple lo esperado."""
    mod = _mod()
    assert_attr(mod, "menu_principal")
    assert_attr(mod, "ejercicios_sugeridos")


def _check_python_soportado() -> None:
    """Verifica que python soportado cumple lo esperado."""
    if sys.version_info < (3, 12):
        raise AssertionError(
            f"Curso requiere Python ≥ 3.12, corriendo {sys.version.split()[0]}"
        )


CHECKS: list[Check] = [
    Check(
        id="existencia.readme",
        title="Existe README.md",
        fn=lambda: _archivo_existe("README.md"),
        category=Category.EXISTENCIA,
        weight=1,
        competencias=["estructura-modulo"],
        hint="Crea el archivo README.md del módulo 02.",
    ),
    Check(
        id="existencia.ambientes",
        title="Existe ambientes_practica.py",
        fn=lambda: _archivo_existe("ambientes_practica.py"),
        category=Category.EXISTENCIA,
        weight=1,
        competencias=["estructura-modulo"],
        hint="Crea `ambientes_practica.py` en el módulo 02.",
    ),
    Check(
        id="ambientes.clase_gestor",
        title="GestorAmbientes define todos los métodos pedagógicos",
        fn=_check_clase_gestor,
        category=Category.FUNCIONALIDAD,
        weight=3,
        competencias=["oop-basica", "venv"],
        hint=(
            "`GestorAmbientes` debe exponer: mostrar_info_python, verificar_venv, "
            "crear_ambiente_venv, listar_paquetes_ejemplo, crear_requirements_ejemplo, "
            "mostrar_buenas_practicas."
        ),
    ),
    Check(
        id="ambientes.verificar_venv_bool",
        title="verificar_venv() retorna bool",
        fn=_check_verificar_venv_retorna_bool,
        category=Category.FUNCIONALIDAD,
        weight=2,
        competencias=["venv", "sys-module"],
        hint="`verificar_venv` debe retornar True si estás en venv, False si no.",
    ),
    Check(
        id="ambientes.funciones_menu",
        title="menu_principal() y ejercicios_sugeridos() existen",
        fn=_check_funciones_menu,
        category=Category.EXISTENCIA,
        weight=1,
        competencias=["estructura-modulo"],
        hint="Define las funciones top-level `menu_principal` y `ejercicios_sugeridos`.",
    ),
    Check(
        id="ambientes.python_soportado",
        title="Python en uso es ≥ 3.12",
        fn=_check_python_soportado,
        category=Category.COMPETENCIA,
        weight=2,
        competencias=["python-version", "venv"],
        hint="Crea tu venv con `python3.12 -m venv venv` o superior.",
    ),
]
