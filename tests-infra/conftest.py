"""Configuración compartida de pytest para los tests del evaluador.

Agrega la raíz del repo a ``sys.path`` para que los tests puedan
importar ``evaluador`` sin depender de `pip install -e .`.
"""

from __future__ import annotations

import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
