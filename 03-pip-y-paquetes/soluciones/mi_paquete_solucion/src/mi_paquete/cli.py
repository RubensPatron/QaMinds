"""Entry point instalado como ``mi-paquete`` vía ``[project.scripts]``."""

from __future__ import annotations

import argparse
import sys

from mi_paquete.core import VERSION, saludar


def main(argv: list[str] | None = None) -> int:
    """Punto de entrada CLI. Retorna exit code."""
    parser = argparse.ArgumentParser(
        prog="mi-paquete",
        description="Demo CLI del paquete de referencia del módulo 03.",
    )
    parser.add_argument("nombre", help="A quién saludar")
    parser.add_argument(
        "-e", "--entusiasmo", type=int, default=1, help="N de signos '!'"
    )
    parser.add_argument("--version", action="version", version=VERSION)
    args = parser.parse_args(argv)

    try:
        print(saludar(args.nombre, entusiasmo=args.entusiasmo))
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
