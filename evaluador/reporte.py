"""Presentación de reportes: terminal con colores + progreso.json."""

from __future__ import annotations

import json
import os
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable

from evaluador.core import Estado, ModuleReport

# ---------------------------------------------------------------------------
# Colores ANSI (sin dependencias externas).
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class _AnsiPalette:
    reset: str = "\x1b[0m"
    bold: str = "\x1b[1m"
    dim: str = "\x1b[2m"
    green: str = "\x1b[32m"
    red: str = "\x1b[31m"
    yellow: str = "\x1b[33m"
    cyan: str = "\x1b[36m"
    grey: str = "\x1b[90m"


_ENABLED = _AnsiPalette()
_DISABLED = _AnsiPalette(
    reset="", bold="", dim="", green="", red="", yellow="", cyan="", grey=""
)


def _palette() -> _AnsiPalette:
    if os.environ.get("NO_COLOR"):
        return _DISABLED
    if not sys.stdout.isatty():
        return _DISABLED
    return _ENABLED


_ESTADO_ICONO = {
    Estado.PASS: "✅",
    Estado.FAIL: "❌",
    Estado.ERROR: "💥",
    Estado.SKIP: "⏭️ ",
}


def _color_estado(estado: Estado, pal: _AnsiPalette) -> str:
    return {
        Estado.PASS: pal.green,
        Estado.FAIL: pal.red,
        Estado.ERROR: pal.red + pal.bold,
        Estado.SKIP: pal.grey,
    }[estado]


# ---------------------------------------------------------------------------
# Impresión de reportes.
# ---------------------------------------------------------------------------


def print_module_report(report: ModuleReport, verbose: bool = True) -> None:
    """Imprime un `ModuleReport` formateado en la terminal."""
    pal = _palette()
    print()
    print(f"{pal.bold}{pal.cyan}▶ {report.module}{pal.reset}")
    print(f"  {pal.dim}{'─' * (len(report.module) + 2)}{pal.reset}")

    for r in report.results:
        icono = _ESTADO_ICONO[r.status]
        color = _color_estado(r.status, pal)
        peso = f"{pal.dim}({r.weight}pt){pal.reset}"
        print(f"  {icono} {color}{r.title}{pal.reset} {peso}")
        if verbose and r.status is not Estado.PASS:
            if r.error:
                primera = r.error.strip().splitlines()[0]
                print(f"       {pal.dim}→ {primera}{pal.reset}")
            if r.hint:
                print(f"       {pal.yellow}💡 {r.hint}{pal.reset}")

    _print_resumen(report, pal)


def _print_resumen(report: ModuleReport, pal: _AnsiPalette) -> None:
    pct = report.percentage
    color = pal.green if pct >= 80 else pal.yellow if pct >= 50 else pal.red
    print()
    print(
        f"  Score: {color}{pal.bold}{report.score}/{report.max_score}"
        f" ({pct:.1f}%){pal.reset}"
        f"   {pal.green}{report.passed}✅{pal.reset}"
        f"  {pal.red}{report.failed}❌{pal.reset}"
        f"  {pal.red}{report.errored}💥{pal.reset}"
        f"  {pal.grey}{report.skipped}⏭{pal.reset}"
    )
    comps = report.competencias_estado()
    if comps:
        print(f"  {pal.dim}Competencias:{pal.reset}")
        for comp, estado in sorted(comps.items()):
            ico = {"ok": "✅", "partial": "🟡", "fail": "❌"}[estado]
            print(f"    {ico} {comp}")


def print_summary(reports: list[ModuleReport]) -> None:
    """Tabla resumen de todos los módulos evaluados."""
    pal = _palette()
    print()
    print(f"{pal.bold}{'═' * 60}{pal.reset}")
    print(f"{pal.bold}  RESUMEN DEL CURSO{pal.reset}")
    print(f"{pal.bold}{'═' * 60}{pal.reset}")

    if not reports:
        print(f"  {pal.grey}(sin módulos evaluados){pal.reset}")
        return

    ancho = max(len(r.module) for r in reports)
    total_score = 0
    total_max = 0
    for r in reports:
        pct = r.percentage
        color = pal.green if pct >= 80 else pal.yellow if pct >= 50 else pal.red
        grafico = _barra(pct, ancho_total=24)
        print(
            f"  {r.module:<{ancho}}  {grafico}  "
            f"{color}{pct:5.1f}%{pal.reset}  "
            f"{pal.dim}({r.score}/{r.max_score}){pal.reset}"
        )
        total_score += r.score
        total_max += r.max_score

    pct_total = (total_score / total_max * 100.0) if total_max else 0.0
    color_total = (
        pal.green if pct_total >= 80 else pal.yellow if pct_total >= 50 else pal.red
    )
    print(f"{pal.dim}{'─' * 60}{pal.reset}")
    print(
        f"  {pal.bold}Total{pal.reset}{' ' * (ancho - 5)}  "
        f"{_barra(pct_total, ancho_total=24)}  "
        f"{color_total}{pal.bold}{pct_total:5.1f}%{pal.reset}  "
        f"{pal.dim}({total_score}/{total_max}){pal.reset}"
    )
    print()


def _barra(porcentaje: float, ancho_total: int = 20) -> str:
    llenos = round(porcentaje / 100.0 * ancho_total)
    vacios = ancho_total - llenos
    return "█" * llenos + "░" * vacios


# ---------------------------------------------------------------------------
# progreso.json
# ---------------------------------------------------------------------------


def write_progreso_json(
    reports: Iterable[ModuleReport],
    destino: Path,
) -> Path:
    reports = list(reports)
    total_score = sum(r.score for r in reports)
    total_max = sum(r.max_score for r in reports)
    data = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "summary": {
            "total_score": total_score,
            "total_max": total_max,
            "percentage": round(
                (total_score / total_max * 100.0) if total_max else 0.0, 2
            ),
            "modules_evaluated": len(reports),
            "modules_passing": sum(1 for r in reports if r.percentage >= 80.0),
        },
        "modules": {r.module: r.to_dict() for r in reports},
    }
    destino.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    return destino
