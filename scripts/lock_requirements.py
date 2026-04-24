"""Regenera los requirements lockeados con pip-tools.

Uso pedagogico:
    python scripts/lock_requirements.py            # lockea todos
    python scripts/lock_requirements.py --check    # falla si hay drift
    python scripts/lock_requirements.py 02         # solo proyecto 02

Por que pip-compile y no ``pip freeze``:

* ``pip freeze`` captura TODO el venv (incluye herramientas de dev
  como pytest aunque no esten en requirements.in). Eso hace los locks
  ruidosos y no portables entre proyectos.
* ``pip-compile`` lee solamente el ``.in`` y resuelve transitivos
  hasta llegar a un set minimo, con anotaciones ``# via X`` que dicen
  por que cada paquete esta en el lock. Mucho mas auditable.

Pipeline:
    requirements.in  (humano, con `>=`)
         |
         v   pip-compile
    requirements.txt (lockfile, con `==`, autogenerado)
         |
         v   pip install -r requirements.txt
       venv reproducible
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path
from typing import Iterable

ROOT = Path(__file__).resolve().parent.parent

# Mapping nombre-corto -> (carpeta_relativa, fichero_in, fichero_out)
# pylint: disable=consider-using-namedtuple-or-dataclass
TARGETS: dict[str, tuple[Path, str, str]] = {
    "01": (
        ROOT / "proyectos-practicos" / "01-calculadora-web",
        "requirements.in",
        "requirements.txt",
    ),
    "02": (
        ROOT / "proyectos-practicos" / "02-task-manager",
        "requirements.in",
        "requirements.txt",
    ),
    # Master se lockea aparte por su tamano: tarda mas y trae deps
    # que requieren toolchain nativo (ruamel.yaml.clib via semgrep).
    # Si en algun momento se quiere lockear, descomentar:
    # "master": (ROOT, "requirements-master.in", "requirements-master.txt"),
}


def _have_pip_compile() -> bool:
    """Detecta si ``pip-compile`` esta disponible.

    Lo verificamos antes de intentar correrlo para dar un error util
    en lugar del clasico ``FileNotFoundError`` de subprocess.

    Probamos ``python -m piptools`` (modulo) en lugar del script
    ``pip-compile`` del PATH para garantizar que usamos el mismo
    Python que esta corriendo el script y evitar mezclar versiones.
    """
    result = subprocess.run(
        [sys.executable, "-m", "piptools", "--help"],
        capture_output=True,
    )
    return result.returncode == 0


def _pip_compile_cmd() -> list[str]:
    """Comando base para invocar pip-compile en el Python actual."""
    return [sys.executable, "-m", "piptools", "compile"]


def lock_target(label: str, *, check: bool = False) -> bool:
    """Lockea (o verifica) un target. Devuelve ``True`` si paso.

    Si ``check=True``, la salida se redirige a un fichero temporal
    y se compara con el lockfile actual; un drift hace que devuelva
    ``False`` sin sobreescribir nada (modo CI).
    """
    folder, in_name, out_name = TARGETS[label]
    in_path = folder / in_name
    out_path = folder / out_name

    if not in_path.exists():
        print(f"[SKIP] {label}: {in_path} no existe")
        return True

    cmd = _pip_compile_cmd() + [
        "--quiet",
        "--strip-extras",
        "--resolver=backtracking",
        f"--output-file={out_path}",
        str(in_path),
    ]
    if check:
        # Modo CI: regeneramos a un fichero temporal y comparamos
        # contra el lockfile committeado para detectar drift.
        return _check_no_drift(label, in_path, out_path)

    print(f"[LOCK] {label}: {in_path.name} -> {out_path.name}")
    result = subprocess.run(cmd, cwd=folder)
    return result.returncode == 0


def _check_no_drift(label: str, in_path: Path, out_path: Path) -> bool:
    """Regenera a un tmp y compara hash con el lockfile actual."""
    import hashlib
    import tempfile

    if not out_path.exists():
        print(f"[FAIL] {label}: lockfile {out_path.name} falta")
        return False

    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".txt", delete=False, encoding="utf-8"
    ) as tmp:
        tmp_path = Path(tmp.name)
    try:
        cmd = _pip_compile_cmd() + [
            "--quiet",
            "--strip-extras",
            "--resolver=backtracking",
            f"--output-file={tmp_path}",
            str(in_path),
        ]
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"[FAIL] {label}: pip-compile fallo")
            print(result.stderr[-500:])
            return False
        # Comparamos quitando la primera linea de comentario que
        # incluye la ruta absoluta del comando (cambia entre maquinas).
        current = _strip_header(out_path.read_text(encoding="utf-8"))
        regenerated = _strip_header(tmp_path.read_text(encoding="utf-8"))
        if current.strip() == regenerated.strip():
            print(f"[OK] {label}: lockfile sincronizado")
            return True
        # Hash para diagnostico rapido.
        h1 = hashlib.sha256(current.encode()).hexdigest()[:8]
        h2 = hashlib.sha256(regenerated.encode()).hexdigest()[:8]
        print(
            f"[DRIFT] {label}: lockfile desactualizado "
            f"(repo {h1} vs regenerado {h2}). Corre el script sin --check."
        )
        return False
    finally:
        tmp_path.unlink(missing_ok=True)


def _strip_header(text: str) -> str:
    """Quita las primeras lineas autogeneradas que contienen rutas."""
    lines = text.splitlines()
    return "\n".join(lines[6:])  # las primeras 6 son el header de pip-compile


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "targets",
        nargs="*",
        choices=list(TARGETS.keys()) + [],
        help="Targets a procesar (default: todos).",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="No regenera; solo verifica drift. Exit 1 si esta desactualizado.",
    )
    args = parser.parse_args(list(argv) if argv is not None else None)

    if not _have_pip_compile():
        print(
            "ERROR: pip-compile no esta instalado. Instalalo con:\n"
            "    pip install pip-tools",
            file=sys.stderr,
        )
        return 2

    targets = args.targets or list(TARGETS.keys())
    all_ok = True
    for label in targets:
        if not lock_target(label, check=args.check):
            all_ok = False
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
