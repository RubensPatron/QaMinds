"""Sistema de evaluación del curso de Python.

Expone un contrato declarativo de checks que cada módulo del curso
implementa en su propio `checks.py`. El evaluador los corre y produce
un reporte en terminal y un `progreso.json` con score, competencias
adquiridas y retroalimentación específica.

Uso típico:

    python -m evaluador                        # Evalúa todos los módulos
    python -m evaluador 01-python-basico       # Evalúa un módulo
    python -m evaluador --json                 # Escribe progreso.json
"""

from evaluador.core import Category, Check, CheckResult, Estado, ModuleReport
from evaluador.runner import run_checks

__all__ = [
    "Category",
    "Check",
    "CheckResult",
    "Estado",
    "ModuleReport",
    "run_checks",
]
