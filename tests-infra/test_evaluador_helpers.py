"""Tests de `evaluador.helpers`: utilidades para escribir checks."""

from __future__ import annotations

from pathlib import Path

import pytest

from evaluador.helpers import (
    assert_attr,
    assert_close,
    assert_equal,
    assert_raises,
    load_exercise,
)


@pytest.fixture
def ejercicio_tmp(tmp_path: Path) -> Path:
    """Crea un archivo .py de ejercicio mínimo en tmp_path."""
    p = tmp_path / "ej_demo.py"
    p.write_text(
        "CONSTANTE = 42\n"
        "def sumar(a, b):\n"
        "    return a + b\n"
        "class Cal:\n"
        "    pass\n",
        encoding="utf-8",
    )
    return p


class TestLoadExercise:
    def test_carga_un_archivo_valido(self, ejercicio_tmp: Path) -> None:
        mod = load_exercise(ejercicio_tmp)
        assert mod.CONSTANTE == 42
        assert mod.sumar(2, 3) == 5

    def test_archivo_inexistente_lanza_assertion_error(self, tmp_path: Path) -> None:
        with pytest.raises(AssertionError, match="No existe"):
            load_exercise(tmp_path / "no_existe.py")

    def test_archivo_con_sintaxis_invalida_lanza_assertion_error(
        self, tmp_path: Path
    ) -> None:
        mal = tmp_path / "roto.py"
        mal.write_text("def x( :", encoding="utf-8")
        with pytest.raises(AssertionError, match="Error importando"):
            load_exercise(mal)

    def test_alias_permite_recargar_sin_colision(self, ejercicio_tmp: Path) -> None:
        mod1 = load_exercise(ejercicio_tmp, alias="demo")
        mod2 = load_exercise(ejercicio_tmp, alias="demo")
        assert mod1 is not mod2  # recarga fresca


class TestAssertAttr:
    def test_atributo_presente(self, ejercicio_tmp: Path) -> None:
        mod = load_exercise(ejercicio_tmp)
        valor = assert_attr(mod, "CONSTANTE")
        assert valor == 42

    def test_atributo_ausente(self, ejercicio_tmp: Path) -> None:
        mod = load_exercise(ejercicio_tmp)
        with pytest.raises(AssertionError, match="no define"):
            assert_attr(mod, "no_existe")

    def test_tipo_correcto(self, ejercicio_tmp: Path) -> None:
        mod = load_exercise(ejercicio_tmp)
        valor = assert_attr(mod, "CONSTANTE", int)
        assert valor == 42

    def test_tipo_incorrecto(self, ejercicio_tmp: Path) -> None:
        mod = load_exercise(ejercicio_tmp)
        with pytest.raises(AssertionError, match="debería ser"):
            assert_attr(mod, "CONSTANTE", str)


class TestAssertRaises:
    def test_lanza_la_esperada(self) -> None:
        assert_raises(lambda: int("abc"), ValueError)

    def test_no_lanza_nada(self) -> None:
        with pytest.raises(AssertionError, match="terminó sin error"):
            assert_raises(lambda: 1 + 1, ValueError)

    def test_lanza_otra_excepcion(self) -> None:
        def explota():
            raise TypeError("no era esta")

        with pytest.raises(AssertionError, match="se lanzó TypeError"):
            assert_raises(explota, ValueError)

    def test_pasa_args_y_kwargs(self) -> None:
        def dividir(a, b):
            return a / b

        assert_raises(dividir, ZeroDivisionError, 1, b=0)


class TestAssertEqual:
    def test_iguales(self) -> None:
        assert_equal(42, 42)

    def test_diferentes(self) -> None:
        with pytest.raises(AssertionError, match="esperaba 43"):
            assert_equal(42, 43)

    def test_incluye_contexto(self) -> None:
        with pytest.raises(AssertionError, match="\\(sumar 2\\+2\\)"):
            assert_equal(5, 4, contexto="sumar 2+2")


class TestAssertClose:
    def test_cercanos(self) -> None:
        assert_close(0.1 + 0.2, 0.3, tolerancia=1e-9)

    def test_lejanos(self) -> None:
        with pytest.raises(AssertionError, match="esperaba"):
            assert_close(1.0, 2.0, tolerancia=1e-9)

    def test_respeta_tolerancia(self) -> None:
        # Con tolerancia grande, no debería fallar.
        assert_close(1.0, 1.01, tolerancia=0.1)
