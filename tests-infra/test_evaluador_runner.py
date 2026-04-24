"""Tests de `evaluador.runner`: ejecuta checks y clasifica estados."""

from __future__ import annotations

from evaluador.core import Category, Check, Estado
from evaluador.runner import SkipCheck, run_checks


def _mk(id: str, fn, weight: int = 1) -> Check:
    return Check(id=id, title=id, fn=fn, category=Category.FUNCIONALIDAD, weight=weight)


class TestRunChecks:
    def test_check_que_retorna_sin_error_es_pass(self) -> None:
        report = run_checks("m", [_mk("a", lambda: None)])
        assert report.results[0].status is Estado.PASS
        assert report.results[0].error is None
        assert report.results[0].hint is None

    def test_assertion_error_es_fail(self) -> None:
        def falla():
            raise AssertionError("mensaje claro")

        report = run_checks("m", [_mk("a", falla)])
        r = report.results[0]
        assert r.status is Estado.FAIL
        assert r.error == "mensaje claro"

    def test_assertion_error_sin_mensaje_tiene_fallback(self) -> None:
        def falla():
            raise AssertionError()

        report = run_checks("m", [_mk("a", falla)])
        assert report.results[0].error == "AssertionError sin mensaje"

    def test_excepcion_inesperada_es_error(self) -> None:
        def boom():
            raise ValueError("kaboom")

        report = run_checks("m", [_mk("a", boom)])
        r = report.results[0]
        assert r.status is Estado.ERROR
        assert "ValueError" in (r.error or "")
        assert "kaboom" in (r.error or "")

    def test_skipcheck_es_skip(self) -> None:
        def skip():
            raise SkipCheck("no aplica aún")

        report = run_checks("m", [_mk("a", skip)])
        r = report.results[0]
        assert r.status is Estado.SKIP
        assert r.error == "no aplica aún"

    def test_hint_solo_aparece_si_no_paso(self) -> None:
        ok = Check(id="ok", title="ok", fn=lambda: None, hint="pista")
        fail = Check(
            id="fail",
            title="fail",
            fn=lambda: (_ for _ in ()).throw(AssertionError("x")),
            hint="pista",
        )
        report = run_checks("m", [ok, fail])
        assert report.results[0].hint is None
        assert report.results[1].hint == "pista"

    def test_duration_ms_siempre_es_entero_no_negativo(self) -> None:
        report = run_checks("m", [_mk("a", lambda: None)])
        assert isinstance(report.results[0].duration_ms, int)
        assert report.results[0].duration_ms >= 0

    def test_orden_preservado(self) -> None:
        ids = ["a", "b", "c", "d"]
        report = run_checks("m", [_mk(i, lambda: None) for i in ids])
        assert [r.id for r in report.results] == ids
