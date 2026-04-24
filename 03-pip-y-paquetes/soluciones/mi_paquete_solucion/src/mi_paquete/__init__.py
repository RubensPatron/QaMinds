"""API pública de ``mi_paquete``.

Convención:
- Lo que esté aquí es "estable" para consumidores externos.
- El resto (``core``, ``cli``) se considera interno salvo que se
  re-exporte aquí.
"""

from mi_paquete.core import VERSION, saludar

__all__ = ["VERSION", "saludar"]
__version__ = VERSION
