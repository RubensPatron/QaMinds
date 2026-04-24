"""Tipos base del evaluador.

Un `Check` es una unidad declarativa de evaluación: un callable sin
argumentos que levanta una excepción (normalmente `AssertionError`) si
la condición no se cumple, o retorna sin error si pasa.

Cada check declara su peso, la competencia que acredita y una pista
(`hint`) que se muestra cuando falla.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Callable, List, Optional


class Estado(str, Enum):
    """Estado final de un check."""

    PASS = "pass"
    FAIL = "fail"
    ERROR = "error"  # fallo inesperado (no-AssertionError)
    SKIP = "skip"


class Category(str, Enum):
    """Dimensión pedagógica de un check."""

    EXISTENCIA = "existencia"  # El archivo / función / clase existe
    FUNCIONALIDAD = "funcionalidad"  # Hace lo que debe en casos normales
    EDGE = "edge"  # Casos borde / errores esperados
    COMPETENCIA = "competencia"  # Uso de un concepto específico
    CALIDAD = "calidad"  # Estilo, docstrings, type hints


@dataclass
class Check:
    """Unidad de evaluación declarativa."""

    id: str
    title: str
    fn: Callable[[], None]
    category: Category = Category.FUNCIONALIDAD
    weight: int = 1
    competencias: List[str] = field(default_factory=list)
    hint: Optional[str] = None
    solucion: Optional[str] = None


@dataclass
class CheckResult:
    """Resultado de ejecutar un `Check`."""

    id: str
    title: str
    status: Estado
    category: Category
    weight: int
    competencias: List[str]
    error: Optional[str] = None
    hint: Optional[str] = None
    duration_ms: int = 0

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "status": self.status.value,
            "category": self.category.value,
            "weight": self.weight,
            "competencias": list(self.competencias),
            "error": self.error,
            "hint": self.hint,
            "duration_ms": self.duration_ms,
        }


@dataclass
class ModuleReport:
    """Reporte agregado de un módulo."""

    module: str
    results: List[CheckResult]

    @property
    def max_score(self) -> int:
        return sum(r.weight for r in self.results)

    @property
    def score(self) -> int:
        return sum(r.weight for r in self.results if r.status is Estado.PASS)

    @property
    def percentage(self) -> float:
        return (self.score / self.max_score * 100.0) if self.max_score else 0.0

    @property
    def passed(self) -> int:
        return sum(1 for r in self.results if r.status is Estado.PASS)

    @property
    def failed(self) -> int:
        return sum(1 for r in self.results if r.status is Estado.FAIL)

    @property
    def errored(self) -> int:
        return sum(1 for r in self.results if r.status is Estado.ERROR)

    @property
    def skipped(self) -> int:
        return sum(1 for r in self.results if r.status is Estado.SKIP)

    def competencias_estado(self) -> dict[str, str]:
        """Para cada competencia, estado agregado: ok | partial | fail."""
        total: dict[str, list[bool]] = {}
        for r in self.results:
            for comp in r.competencias:
                total.setdefault(comp, []).append(r.status is Estado.PASS)
        resumen: dict[str, str] = {}
        for comp, pases in total.items():
            if all(pases):
                resumen[comp] = "ok"
            elif any(pases):
                resumen[comp] = "partial"
            else:
                resumen[comp] = "fail"
        return resumen

    def to_dict(self) -> dict:
        return {
            "module": self.module,
            "score": self.score,
            "max_score": self.max_score,
            "percentage": round(self.percentage, 2),
            "passed": self.passed,
            "failed": self.failed,
            "errored": self.errored,
            "skipped": self.skipped,
            "competencias": self.competencias_estado(),
            "checks": [r.to_dict() for r in self.results],
        }
