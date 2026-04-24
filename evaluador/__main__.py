"""CLI del evaluador.

Ejemplos:

    python -m evaluador                      # Todos los módulos
    python -m evaluador 01-python-basico     # Uno solo
    python -m evaluador --json               # Escribe progreso.json
    python -m evaluador --quiet              # Solo resumen final
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from evaluador.discovery import discover_modulos, load_checks, root_dir
from evaluador.reporte import print_module_report, print_summary, write_progreso_json
from evaluador.runner import run_checks


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="python -m evaluador",
        description="Evaluador declarativo del curso de Python.",
    )
    parser.add_argument(
        "modulos",
        nargs="*",
        help="Módulos a evaluar (por defecto: todos los descubiertos).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Escribe progreso.json en la raíz del repo.",
    )
    parser.add_argument(
        "--json-path",
        type=Path,
        default=None,
        help="Ruta del progreso.json (por defecto: <raíz>/progreso.json).",
    )
    parser.add_argument(
        "--quiet",
        action="store_true",
        help="Solo imprime el resumen final.",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Sale con código !=0 si algún check falla.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    # En Windows, stdout/stderr por defecto usan cp1252 y los iconos
    # unicode revientan cuando se redirige la salida con `| tee` o `| tail`.
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            try:
                reconfigure(encoding="utf-8", errors="replace")
            except (ValueError, OSError):
                pass

    args = _parse_args(argv)
    base = root_dir()

    modulos = args.modulos or discover_modulos(base)
    if not modulos:
        print("No se encontraron módulos con checks.py")
        return 1

    reports = []
    for m in modulos:
        try:
            checks = load_checks(m, base)
        except FileNotFoundError:
            print(f"⚠️  {m}: no tiene checks.py, se omite")
            continue
        report = run_checks(m, checks)
        reports.append(report)
        if not args.quiet:
            print_module_report(report)

    print_summary(reports)

    if args.json or args.json_path:
        destino = args.json_path or base / "progreso.json"
        path = write_progreso_json(reports, destino)
        print(f"📝 progreso.json escrito en {path}")

    if args.strict and any(r.failed or r.errored for r in reports):
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
