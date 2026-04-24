#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Utilidad de validación para CI/CD
=================================
Valida la estructura y configuración del curso de Python
"""

import argparse
import os
import sys
from pathlib import Path

# ---- UTF-8 everywhere ----
os.environ.setdefault("PYTHONUTF8", "1")
os.environ.setdefault("PYTHONIOENCODING", "utf-8")

# Configurar salida para Windows
if sys.platform.startswith("win"):
    try:
        # Intentar reconfigurar para Python 3.8+
        if hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # type: ignore
            sys.stderr.reconfigure(encoding="utf-8", errors="replace")  # type: ignore
    except (AttributeError, OSError):
        # Fallback para versiones anteriores o si falla la reconfiguración
        pass

# Módulos requeridos del curso
REQUIRED_MODULES = [
    "01-python-basico",
    "02-ambientes-virtuales",
    "02.5-pre-commit-y-linting",
    "03-pip-y-paquetes",
    "04-behave-bdd",
    "05-git-basico",
    "06-gitlab-cicd",
    "07-appium-mobile-testing",
    "08-android-studio",
    "proyectos-practicos",
]

REQUIRED_FILES_PER_MODULE = ["README.md", "init_module.py"]


def print_with_emoji(emoji_code, fallback, message):
    """Imprime mensaje con emoji o fallback seguro para Windows"""
    try:
        print(f"{emoji_code} {message}")
    except (UnicodeEncodeError, UnicodeError):
        print(f"{fallback} {message}")


def print_status(message: str, success: bool = True):
    """Imprime mensaje con estado"""
    if success:
        print_with_emoji("✅", "[OK]", message)
    else:
        print_with_emoji("❌", "[ERROR]", message)


def validate_course_structure():
    """Valida la estructura completa del curso"""
    print_with_emoji("🔍", "[INFO]", "Validando estructura del curso...")
    all_valid = True

    for module in REQUIRED_MODULES:
        module_path = Path(module)

        if not module_path.exists():
            print_status(f"Módulo faltante: {module}", False)
            all_valid = False
            continue

        print_status(f"Módulo encontrado: {module}")

        # Verificar archivos requeridos
        missing_files = []
        for required_file in REQUIRED_FILES_PER_MODULE:
            file_path = module_path / required_file
            if not file_path.exists():
                missing_files.append(required_file)

        if missing_files:
            print_with_emoji(
                "⚠️", "[WARN]", f"Archivos faltantes en {module}: {missing_files}"
            )
            all_valid = False

    return all_valid


def validate_root_files():
    """Valida archivos requeridos en la raíz"""
    print_with_emoji("📋", "[INFO]", "Validando archivos de configuración...")

    required_files = [
        "README.md",
        "setup_inicial.py",
        "requirements-master.txt",
        ".gitlab-ci.yml",
        "pyproject.toml",
        "package.json",
        ".gitignore",
    ]

    all_valid = True
    for file_name in required_files:
        if Path(file_name).exists():
            print_status(f"Archivo encontrado: {file_name}")
        else:
            print_status(f"Archivo faltante: {file_name}", False)
            all_valid = False

    return all_valid


def validate_python_files():
    """Valida que los archivos Python principales existan"""
    print_with_emoji("🐍", "[INFO]", "Validando archivos Python principales...")

    python_files = [
        "setup_inicial.py",
        "validate_course.py",
        "init_module.py",
        "run_pipeline_local.py",
    ]

    all_valid = True
    for py_file in python_files:
        if Path(py_file).exists():
            print_status(f"Script Python encontrado: {py_file}")
        else:
            print_status(f"Script Python faltante: {py_file}", False)
            all_valid = False

    return all_valid


def main():
    """Función principal"""
    parser = argparse.ArgumentParser(description="Validador del curso de Python")
    parser.add_argument(
        "--validate-only",
        action="store_true",
        help="Solo validar estructura (modo CI/CD)",
    )
    args = parser.parse_args()

    if args.validate_only:
        print_with_emoji("🔍", "[INFO]", "MODO VALIDACIÓN - CI/CD")

        # Validaciones principales
        structure_valid = validate_course_structure()
        root_files_valid = validate_root_files()
        python_files_valid = validate_python_files()

        # Resultado final
        all_valid = structure_valid and root_files_valid and python_files_valid

        if all_valid:
            print_with_emoji("✅", "[SUCCESS]", "Validación exitosa")
            sys.exit(0)
        else:
            print_with_emoji("❌", "[ERROR]", "Validación fallida")
            sys.exit(1)
    else:
        print_with_emoji("🚀", "[START]", "Iniciando validación completa del curso...")

        # Validaciones completas
        structure_valid = validate_course_structure()
        root_files_valid = validate_root_files()
        python_files_valid = validate_python_files()

        all_valid = structure_valid and root_files_valid and python_files_valid

        if all_valid:
            print_with_emoji("🎉", "[SUCCESS]", "¡TODO EL CURSO ESTÁ COMPLETO!")
            print_with_emoji("📚", "[INFO]", "Puedes proceder con confianza.")
        else:
            print_with_emoji("❌", "[ERROR]", "Hay problemas que necesitan atención.")
            print_with_emoji("🔧", "[INFO]", "Revisa los errores arriba y corrigelos.")

        return all_valid


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print_with_emoji("❌", "[ERROR]", f"Error durante validación: {e}")
        sys.exit(1)
