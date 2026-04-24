"""Tests de `evaluador.core`: Check, CheckResult, ModuleReport."""

from __future__ import annotations

import pytest

from evaluador.core import Category, Check, CheckResult, Estado, ModuleReport


def _resultado(
    *,
    id: str = "c1",
    status: Estado = Estado.PASS,
    weight: int = 1,
    competencias: list[str] | None = None,
) -> CheckResult:
    return CheckResult(
        id=id,
        title=id,
        status=status,
        category=Category.FUNCIONALIDAD,
        weight=weight,
        competencias=list(competencias or []),
    )


class TestCheck:
    def test_defaults(self) -> None:
        check = Check(id="x", title="X", fn=lambda: None)
        assert check.category is Category.FUNCIONALIDAD
        assert check.weight == 1
        assert check.competencias == []
        assert check.hint is None
        assert check.solucion is None


class TestCheckResult:
    def test_to_dict_serializa_enums_como_string(self) -> None:
        r = _resultado(status=Estado.FAIL)
        r.error = "boom"
        r.hint = "arregla X"
        r.duration_ms = 12

        d = r.to_dict()
        assert d["status"] == "fail"
        assert d["category"] == "funcionalidad"
        assert d["error"] == "boom"
        assert d["hint"] == "arregla X"
        assert d["duration_ms"] == 12
        assert d["competencias"] == []


class TestModuleReport:
    def test_score_suma_pesos_solo_de_pases(self) -> None:
        report = ModuleReport(
            module="demo",
            results=[
                _resultado(id="a", status=Estado.PASS, weight=3),
                _resultado(id="b", status=Estado.FAIL, weight=2),
                _resultado(id="c", status=Estado.SKIP, weight=5),
            ],
        )
        assert report.score == 3
        assert report.max_score == 10
        assert report.percentage == pytest.approx(30.0)

    def test_contadores_por_estado(self) -> None:
        report = ModuleReport(
            module="demo",
            results=[
                _resultado(status=Estado.PASS),
                _resultado(status=Estado.PASS),
                _resultado(status=Estado.FAIL),
                _resultado(status=Estado.ERROR),
                _resultado(status=Estado.SKIP),
            ],
        )
        assert report.passed == 2
        assert report.failed == 1
        assert report.errored == 1
        assert report.skipped == 1

    def test_percentage_con_max_score_cero(self) -> None:
        report = ModuleReport(module="vacio", results=[])
        assert report.percentage == 0.0

    def test_competencias_estado_agrega_resultados(self) -> None:
        report = ModuleReport(
            module="demo",
            results=[
                _resultado(id="a", status=Estado.PASS, competencias=["comp1"]),
                _resultado(id="b", status=Estado.PASS, competencias=["comp1"]),
                _resultado(id="c", status=Estado.FAIL, competencias=["comp2"]),
                _resultado(id="d", status=Estado.PASS, competencias=["comp2"]),
                _resultado(id="e", status=Estado.FAIL, competencias=["comp3"]),
            ],
        )
        estado = report.competencias_estado()
        assert estado["comp1"] == "ok"  # todos pasan
        assert estado["comp2"] == "partial"  # uno falla, uno pasa
        assert estado["comp3"] == "fail"  # ninguno pasa

    def test_to_dict_tiene_forma_esperada(self) -> None:
        report = ModuleReport(
            module="demo",
            results=[_resultado(status=Estado.PASS, competencias=["c1"])],
        )
        d = report.to_dict()
        assert d["module"] == "demo"
        assert d["score"] == 1
        assert d["max_score"] == 1
        assert d["percentage"] == 100.0
        assert d["competencias"] == {"c1": "ok"}
        assert isinstance(d["checks"], list) and len(d["checks"]) == 1
