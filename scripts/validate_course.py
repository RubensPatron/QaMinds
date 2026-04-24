#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Utilidad de validación para CI/CD
=================================
Valida la estructura y configuración del curso de Python.

Genera `validation-report.xml` en formato JUnit para que GitLab CI pueda
consumirlo como `artifacts.reports.junit`.
"""

import argparse
import os
import sys
import time
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import List, Optional, Tuple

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


# ---------------------------------------------------------------------------
# Recoleccion de resultados para JUnit XML
# ---------------------------------------------------------------------------


class TestCase:
    """Un caso de prueba individual para el reporte JUnit."""

    def __init__(self, classname: str, name: str):
        self.classname = classname
        self.name = name
        self.failure: Optional[str] = None
        self.time: float = 0.0

    def fail(self, message: str) -> None:
        self.failure = message


class TestSuite:
    """Agrupacion de TestCase por categoria."""

    def __init__(self, name: str):
        self.name = name
        self.cases: List[TestCase] = []

    def add(self, case: TestCase) -> None:
        self.cases.append(case)

    @property
    def failures(self) -> int:
        return sum(1 for c in self.cases if c.failure)

    @property
    def tests(self) -> int:
        return len(self.cases)


def _run_case(
    suite: TestSuite, classname: str, name: str, check
) -> Tuple[bool, TestCase]:
    """Ejecuta un check y registra el resultado como TestCase."""
    case = TestCase(classname, name)
    start = time.perf_counter()
    try:
        ok, msg = check()
    except Exception as exc:  # pragma: no cover - defensa general
        ok, msg = False, f"Excepcion inesperada: {exc}"
    case.time = time.perf_counter() - start
    if not ok:
        case.fail(msg or "check fallo sin mensaje")
    suite.add(case)
    return ok, case


def write_junit_xml(suites: List[TestSuite], out_path: Path) -> None:
    """Escribe un reporte JUnit XML consumible por GitLab CI."""
    root = ET.Element("testsuites")
    total_tests = sum(s.tests for s in suites)
    total_failures = sum(s.failures for s in suites)
    root.set("name", "validate_course")
    root.set("tests", str(total_tests))
    root.set("failures", str(total_failures))

    for suite in suites:
        suite_el = ET.SubElement(
            root,
            "testsuite",
            {
                "name": suite.name,
                "tests": str(suite.tests),
                "failures": str(suite.failures),
            },
        )
        for case in suite.cases:
            case_el = ET.SubElement(
                suite_el,
                "testcase",
                {
                    "classname": case.classname,
                    "name": case.name,
                    "time": f"{case.time:.4f}",
                },
            )
            if case.failure:
                fail_el = ET.SubElement(
                    case_el, "failure", {"message": case.failure[:200]}
                )
                fail_el.text = case.failure

    out_path.write_bytes(ET.tostring(root, encoding="utf-8", xml_declaration=True))


# ---------------------------------------------------------------------------
# Utilidades UI
# ---------------------------------------------------------------------------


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


def validate_course_structure(suite: TestSuite) -> bool:
    """Valida la estructura completa del curso."""
    print_with_emoji("🔍", "[INFO]", "Validando estructura del curso...")
    all_valid = True

    for module in REQUIRED_MODULES:

        def module_exists(m=module):
            exists = Path(m).exists()
            return exists, f"Modulo faltante: {m}"

        ok, _ = _run_case(suite, "modules", f"{module}-exists", module_exists)
        if not ok:
            print_status(f"Módulo faltante: {module}", False)
            all_valid = False
            continue

        print_status(f"Módulo encontrado: {module}")

        # Verificar archivos requeridos
        missing_files: List[str] = []
        for required_file in REQUIRED_FILES_PER_MODULE:
            file_path = Path(module) / required_file

            def file_exists(fp=file_path):
                return fp.exists(), f"Falta {fp}"

            ok, _ = _run_case(
                suite,
                "modules",
                f"{module}-has-{required_file.replace('.', '_')}",
                file_exists,
            )
            if not ok:
                missing_files.append(required_file)

        if missing_files:
            print_with_emoji(
                "⚠️", "[WARN]", f"Archivos faltantes en {module}: {missing_files}"
            )
            all_valid = False

    return all_valid


def validate_root_files(suite: TestSuite) -> bool:
    """Valida archivos requeridos en la raíz."""
    print_with_emoji("📋", "[INFO]", "Validando archivos de configuración...")

    required_files = [
        "README.md",
        "scripts/setup_inicial.py",
        "requirements-master.txt",
        ".gitlab-ci.yml",
        "pyproject.toml",
        "package.json",
        ".gitignore",
    ]

    all_valid = True
    for file_name in required_files:

        def present(fn=file_name):
            return Path(fn).exists(), f"Falta {fn}"

        ok, _ = _run_case(suite, "root_files", file_name.replace(".", "_"), present)
        if ok:
            print_status(f"Archivo encontrado: {file_name}")
        else:
            print_status(f"Archivo faltante: {file_name}", False)
            all_valid = False

    return all_valid


def validate_python_files(suite: TestSuite) -> bool:
    """Valida que los archivos Python principales existan."""
    print_with_emoji("🐍", "[INFO]", "Validando archivos Python principales...")

    python_files = [
        "scripts/setup_inicial.py",
        "scripts/validate_course.py",
        "scripts/init_module.py",
        "scripts/run_pipeline_local.py",
    ]

    all_valid = True
    for py_file in python_files:

        def present(fn=py_file):
            return Path(fn).exists(), f"Falta {fn}"

        ok, _ = _run_case(suite, "python_files", py_file.replace(".", "_"), present)
        if ok:
            print_status(f"Script Python encontrado: {py_file}")
        else:
            print_status(f"Script Python faltante: {py_file}", False)
            all_valid = False

    return all_valid


def main():
    """Función principal."""
    parser = argparse.ArgumentParser(description="Validador del curso de Python")
    parser.add_argument(
        "--validate-only",
        action="store_true",
        help="Solo validar estructura (modo CI/CD)",
    )
    parser.add_argument(
        "--junit-xml",
        default="validation-report.xml",
        help="Ruta del reporte JUnit XML (default: validation-report.xml)",
    )
    parser.add_argument(
        "--no-junit",
        action="store_true",
        help="No generar reporte JUnit XML",
    )
    args = parser.parse_args()

    modules_suite = TestSuite("validate_course.modules")
    root_suite = TestSuite("validate_course.root_files")
    python_suite = TestSuite("validate_course.python_files")
    suites = [modules_suite, root_suite, python_suite]

    if args.validate_only:
        print_with_emoji("🔍", "[INFO]", "MODO VALIDACIÓN - CI/CD")

        structure_valid = validate_course_structure(modules_suite)
        root_files_valid = validate_root_files(root_suite)
        python_files_valid = validate_python_files(python_suite)

        if not args.no_junit:
            write_junit_xml(suites, Path(args.junit_xml))
            print_with_emoji(
                "📝", "[INFO]", f"Reporte JUnit generado: {args.junit_xml}"
            )

        all_valid = structure_valid and root_files_valid and python_files_valid

        if all_valid:
            print_with_emoji("✅", "[SUCCESS]", "Validación exitosa")
            sys.exit(0)
        else:
            print_with_emoji("❌", "[ERROR]", "Validación fallida")
            sys.exit(1)
    else:
        print_with_emoji("🚀", "[START]", "Iniciando validación completa del curso...")

        structure_valid = validate_course_structure(modules_suite)
        root_files_valid = validate_root_files(root_suite)
        python_files_valid = validate_python_files(python_suite)

        if not args.no_junit:
            write_junit_xml(suites, Path(args.junit_xml))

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
