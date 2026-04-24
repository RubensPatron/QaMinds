"""Hooks globales de Behave para el ejemplo de la calculadora."""

from __future__ import annotations

import sys
from pathlib import Path

# Agrega el dir del paquete al path para que ``import calculadora`` funcione
# sin instalar nada.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


def before_scenario(context, _scenario):  # type: ignore[no-untyped-def]
    """Reinicia estado al inicio de cada escenario."""
    context.error = None
