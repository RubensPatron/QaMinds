"""Tests de `evaluador.discovery`: localiza y carga checks por módulo."""

from __future__ import annotations

from pathlib import Path

import pytest

from evaluador.discovery import MODULOS_CURSO, discover_modulos, load_checks, root_dir


def _crear_modulo_con_checks(base: Path, nombre: str, contenido: str) -> Path:
    mod_dir = base / nombre
    mod_dir.mkdir(parents=True)
    checks_py = mod_dir / "checks.py"
    checks_py.write_text(contenido, encoding="utf-8")
    return checks_py


class TestModulosCurso:
    def test_orden_canonico_incluye_todos_los_modulos_del_curso(self) -> None:
        # Si agregamos un módulo nuevo al curso, debe aparecer aquí
        # y en ese orden. Detecta olvidos en discovery.py.
        esperados = {
            "01-python-basico",
            "02-ambientes-virtuales",
            "02.5-pre-commit-y-linting",
            "03-pip-y-paquetes",
            "04-behave-bdd",
            "05-git-basico",
            "06-gitlab-cicd",
            "07-appium-mobile-testing",
            "08-android-studio",
        }
        assert set(MODULOS_CURSO) == esperados
        assert MODULOS_CURSO == sorted(MODULOS_CURSO, key=lambda m: m.split("-")[0])


class TestRootDir:
    def test_root_contiene_paquete_evaluador(self) -> None:
        assert (root_dir() / "evaluador" / "__init__.py").is_file()


class TestDiscoverModulos:
    def test_retorna_vacio_si_no_hay_checks(self, tmp_path: Path) -> None:
        # tmp_path sin ningún módulo del curso creado.
        assert discover_modulos(tmp_path) == []

    def test_respeta_orden_canonico_y_filtra_faltantes(self, tmp_path: Path) -> None:
        # Solo dos módulos tienen checks.py.
        _crear_modulo_con_checks(tmp_path, "03-pip-y-paquetes", "CHECKS = []\n")
        _crear_modulo_con_checks(tmp_path, "01-python-basico", "CHECKS = []\n")
        encontrados = discover_modulos(tmp_path)
        # El orden debe ser el de MODULOS_CURSO, no el de creación.
        assert encontrados == ["01-python-basico", "03-pip-y-paquetes"]


class TestLoadChecks:
    def test_carga_lista_de_checks(self, tmp_path: Path) -> None:
        _crear_modulo_con_checks(
            tmp_path,
            "01-python-basico",
            """
from evaluador import Check

def _f(): pass

CHECKS = [Check(id='x', title='x', fn=_f)]
""",
        )
        checks = load_checks("01-python-basico", tmp_path)
        assert len(checks) == 1
        assert checks[0].id == "x"

    def test_falla_si_no_hay_checks_py(self, tmp_path: Path) -> None:
        with pytest.raises(FileNotFoundError):
            load_checks("01-python-basico", tmp_path)

    def test_falla_si_checks_no_es_lista(self, tmp_path: Path) -> None:
        _crear_modulo_con_checks(
            tmp_path, "01-python-basico", "CHECKS = 'no soy lista'\n"
        )
        with pytest.raises(TypeError, match="CHECKS"):
            load_checks("01-python-basico", tmp_path)
