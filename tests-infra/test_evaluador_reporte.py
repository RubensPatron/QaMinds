"""Tests de `evaluador.reporte`: `progreso.json` y resumen en terminal."""

from __future__ import annotations

import json
from pathlib import Path

from evaluador.core import Category, CheckResult, Estado, ModuleReport
from evaluador.reporte import print_module_report, print_summary, write_progreso_json


def _resultado(status: Estado = Estado.PASS, weight: int = 1) -> CheckResult:
    return CheckResult(
        id="x",
        title="X",
        status=status,
        category=Category.FUNCIONALIDAD,
        weight=weight,
        competencias=[],
    )


def _report(nombre: str, *, score_pct: float) -> ModuleReport:
    # Construye un reporte con el porcentaje aproximado deseado.
    n_pass = int(score_pct / 10)
    n_fail = 10 - n_pass
    return ModuleReport(
        module=nombre,
        results=(
            [_resultado(Estado.PASS) for _ in range(n_pass)]
            + [_resultado(Estado.FAIL) for _ in range(n_fail)]
        ),
    )


class TestWriteProgresoJson:
    def test_genera_json_con_schema_esperado(self, tmp_path: Path) -> None:
        destino = tmp_path / "progreso.json"
        reports = [_report("m1", score_pct=100.0), _report("m2", score_pct=50.0)]

        ruta = write_progreso_json(reports, destino)
        assert ruta == destino
        assert destino.exists()

        data = json.loads(destino.read_text(encoding="utf-8"))

        # Claves de alto nivel.
        assert set(data) == {"generated_at", "summary", "modules"}

        # Summary agregado.
        s = data["summary"]
        assert s["total_score"] == 15  # 10 + 5
        assert s["total_max"] == 20
        assert s["percentage"] == 75.0
        assert s["modules_evaluated"] == 2
        assert s["modules_passing"] == 1  # solo m1 >= 80%

        # Modules indexados por nombre.
        assert set(data["modules"]) == {"m1", "m2"}
        assert data["modules"]["m1"]["percentage"] == 100.0

    def test_usa_utf8_sin_escapar_acentos(self, tmp_path: Path) -> None:
        destino = tmp_path / "progreso.json"
        r = ModuleReport(
            module="módulo-ñ",
            results=[
                CheckResult(
                    id="a",
                    title="áéíóú",
                    status=Estado.PASS,
                    category=Category.FUNCIONALIDAD,
                    weight=1,
                    competencias=[],
                )
            ],
        )
        write_progreso_json([r], destino)
        texto = destino.read_text(encoding="utf-8")
        # No debe usar \uXXXX para acentos.
        assert "áéíóú" in texto
        assert "\\u" not in texto

    def test_reporte_vacio_no_divide_por_cero(self, tmp_path: Path) -> None:
        destino = tmp_path / "progreso.json"
        write_progreso_json([], destino)
        data = json.loads(destino.read_text(encoding="utf-8"))
        assert data["summary"]["total_score"] == 0
        assert data["summary"]["total_max"] == 0
        assert data["summary"]["percentage"] == 0.0


class TestPrintFunctions:
    """Smoke tests: no revientan y producen salida no vacía."""

    def test_print_module_report(self, capsys) -> None:
        print_module_report(_report("demo", score_pct=80.0))
        out = capsys.readouterr().out
        assert "demo" in out
        assert "Score" in out

    def test_print_summary(self, capsys) -> None:
        print_summary([_report("m1", score_pct=100.0), _report("m2", score_pct=30.0)])
        out = capsys.readouterr().out
        assert "RESUMEN DEL CURSO" in out
        assert "m1" in out and "m2" in out
        assert "Total" in out

    def test_print_summary_sin_reports(self, capsys) -> None:
        print_summary([])
        out = capsys.readouterr().out
        assert "RESUMEN DEL CURSO" in out
