"""Solución de referencia: Gestor de Ambientes Virtuales (Módulo 02).

Esta solución es una versión pulida de ``ambientes_practica.py`` del
módulo. Los cambios respecto al ejercicio:

1. **Type hints completos** (PEP 484) y `from __future__ import annotations`.
2. **No imprimir desde la clase**: la clase devuelve datos; el caller
   decide cómo renderizarlos. Facilita testing.
3. **``subprocess.run`` con `check=True`** y ``capture_output=True``;
   manejo explícito de ``CalledProcessError``.
4. **``pathlib.Path``** en vez de strings para rutas.
5. **Detección robusta de venv activo**: ``sys.prefix != sys.base_prefix``
   funciona en Python 3.3+ sin heurísticas frágiles.
"""

from __future__ import annotations

import platform
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class InfoSistema:
    """Instantánea del intérprete Python activo."""

    version: str
    ejecutable: Path
    es_windows: bool
    en_venv: bool

    @classmethod
    def capturar(cls) -> "InfoSistema":
        return cls(
            version=sys.version.split()[0],
            ejecutable=Path(sys.executable),
            es_windows=platform.system() == "Windows",
            en_venv=sys.prefix != sys.base_prefix,
        )


class GestorAmbientes:
    """Crea, verifica y destruye ambientes virtuales estilo ``venv``.

    Todos los métodos retornan datos (bool/str) en lugar de imprimir,
    para que el código sea testeable desde pytest sin capturar stdout.
    """

    def __init__(self, info: InfoSistema | None = None) -> None:
        self.info = info or InfoSistema.capturar()

    # -- creación --------------------------------------------------------
    def crear(self, destino: Path) -> Path:
        """Crea un venv en ``destino``. Retorna el path creado."""
        destino = Path(destino)
        if destino.exists():
            raise FileExistsError(f"{destino} ya existe")
        subprocess.run(
            [sys.executable, "-m", "venv", str(destino)],
            check=True,
            capture_output=True,
            text=True,
        )
        return destino

    # -- introspección ---------------------------------------------------
    def python_del_venv(self, venv: Path) -> Path:
        """Retorna la ruta al ``python`` del venv (portable Win/Unix)."""
        if self.info.es_windows:
            return venv / "Scripts" / "python.exe"
        return venv / "bin" / "python"

    def esta_activo(self) -> bool:
        """Retorna True si el intérprete actual corre dentro de un venv."""
        return self.info.en_venv

    def comando_activacion(self, venv: Path) -> str:
        """Retorna el comando exacto para activar ``venv`` en esta shell."""
        if self.info.es_windows:
            return str(venv / "Scripts" / "Activate.ps1")
        return f"source {venv / 'bin' / 'activate'}"

    # -- limpieza --------------------------------------------------------
    def eliminar(self, venv: Path) -> None:
        """Borra recursivamente el venv. No-op si no existe."""
        venv = Path(venv)
        if venv.exists():
            shutil.rmtree(venv)


def demo() -> None:
    """Demo ejecutable: `python gestor_ambientes_solucion.py`."""
    gestor = GestorAmbientes()
    print(f"Python {gestor.info.version} en {gestor.info.ejecutable}")
    print(f"¿Dentro de venv?: {gestor.esta_activo()}")
    print(f"SO Windows: {gestor.info.es_windows}")


if __name__ == "__main__":
    demo()
