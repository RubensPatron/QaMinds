"""Shim de compatibilidad: delega al evaluador unificado.

Históricamente este script contenía ~350 líneas de verificaciones ad-hoc
(y tenía un bug: comparaba el dict devuelto por `contar_palabras` con un
entero). Ahora todas esas verificaciones viven en `checks.py` y se corren
desde el paquete `evaluador/` en la raíz del curso.

Se mantiene este archivo solo para que `python verificar_modulo.py` siga
funcionando para estudiantes acostumbrados al comando anterior.
"""

from __future__ import annotations

import runpy
import sys
from pathlib import Path


def main() -> int:
    """Delega al evaluador unificado pasando el modulo actual como argumento."""
    raiz = Path(__file__).resolve().parent.parent
    sys.path.insert(0, str(raiz))
    sys.argv = ["python -m evaluador", "01-python-basico"]
    try:
        runpy.run_module("evaluador", run_name="__main__")
    except SystemExit as exc:
        return int(exc.code or 0)
    return 0


if __name__ == "__main__":
    sys.exit(main())
