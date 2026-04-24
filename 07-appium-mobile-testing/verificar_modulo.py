"""Shim de compatibilidad: delega al evaluador unificado.

Este script antes contenia verificaciones ad-hoc del modulo. Ahora todas
las verificaciones viven en ``checks.py`` y se corren desde el paquete
``evaluador/`` en la raiz del curso.

Se mantiene este archivo solo para que ``python verificar_modulo.py`` siga
funcionando para estudiantes acostumbrados al comando anterior.
"""

from __future__ import annotations

import runpy
import sys
from pathlib import Path

MODULO = "07-appium-mobile-testing"


def main() -> int:
    """Delega al evaluador unificado pasando el modulo actual como argumento."""
    raiz = Path(__file__).resolve().parent.parent
    sys.path.insert(0, str(raiz))
    sys.argv = ["python -m evaluador", MODULO]
    try:
        runpy.run_module("evaluador", run_name="__main__")
    except SystemExit as exc:
        return int(exc.code or 0)
    return 0


if __name__ == "__main__":
    sys.exit(main())
