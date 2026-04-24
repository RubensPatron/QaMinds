"""Ejecutor de checks."""

from __future__ import annotations

import time
import traceback
from typing import Iterable

from evaluador.core import Check, CheckResult, Estado, ModuleReport


def run_checks(module: str, checks: Iterable[Check]) -> ModuleReport:
    """Ejecuta una secuencia de checks y retorna el reporte del módulo."""
    results: list[CheckResult] = []
    for check in checks:
        start = time.perf_counter()
        status: Estado
        error: str | None = None
        try:
            check.fn()
            status = Estado.PASS
        except AssertionError as exc:
            status = Estado.FAIL
            error = str(exc) or "AssertionError sin mensaje"
        except SkipCheck as exc:
            status = Estado.SKIP
            error = str(exc)
        except Exception as exc:  # noqa: BLE001 - queremos capturar todo
            status = Estado.ERROR
            error = f"{type(exc).__name__}: {exc}\n{traceback.format_exc(limit=3)}"
        duration_ms = int((time.perf_counter() - start) * 1000)

        results.append(
            CheckResult(
                id=check.id,
                title=check.title,
                status=status,
                category=check.category,
                weight=check.weight,
                competencias=list(check.competencias),
                error=error,
                hint=check.hint if status is not Estado.PASS else None,
                duration_ms=duration_ms,
            )
        )
    return ModuleReport(module=module, results=results)


class SkipCheck(Exception):
    """Lanzar dentro de `Check.fn` para marcar el check como SKIP."""
