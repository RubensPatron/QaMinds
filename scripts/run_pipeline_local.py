#!/usr/bin/env python3
"""
Script para ejecutar el pipeline de CI/CD localmente
Simula los mismos pasos que se ejecutan en GitLab CI/CD
"""

import os
import subprocess
import sys
from pathlib import Path

# ---- UTF-8 everywhere ----
os.environ.setdefault("PYTHONUTF8", "1")
os.environ.setdefault("PYTHONIOENCODING", "utf-8")
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass


def run_command(command, description, check_exit_code=True, cwd=None):
    """Ejecuta un comando y muestra el resultado"""
    print(f"\n{'=' * 50}")
    print(f"🔄 {description}")
    print(f"{'=' * 50}")
    print(f"Comando: {command}")

    try:
        result = subprocess.run(
            command, shell=True, capture_output=True, text=True, cwd=cwd or os.getcwd()
        )

        if result.stdout:
            print("📤 STDOUT:")
            print(result.stdout)

        if result.stderr:
            print("📥 STDERR:")
            print(result.stderr)

        if check_exit_code and result.returncode != 0:
            print(f"❌ Error: El comando falló con código {result.returncode}")
            return False
        elif result.returncode == 0:
            print("✅ Comando ejecutado exitosamente")
        else:
            print(f"⚠️ Comando completado con código {result.returncode}")

        return result.returncode == 0

    except Exception as e:
        print(f"❌ Excepción ejecutando comando: {e}")
        return False


def check_dependencies():
    """Verifica que las dependencias necesarias estén instaladas"""
    print("\n🔍 Verificando dependencias...")

    # Python dependencies
    python_deps = [
        ("black", "black --version"),
        ("flake8", "flake8 --version"),
        ("isort", "isort --version"),
        ("mypy", "mypy --version"),
        ("pylint", "pylint --version"),
        ("pytest", "pytest --version"),
        ("behave", "behave --version"),
        ("bandit", "bandit --version"),
        ("pip-audit", "pip-audit --version"),
    ]

    missing_python_deps = []
    for dep, cmd in python_deps:
        if not run_command(cmd, f"Verificando {dep}", check_exit_code=False):
            missing_python_deps.append(dep)

    if missing_python_deps:
        print(f"\n❌ Faltan dependencias de Python: {', '.join(missing_python_deps)}")
        print("💡 Instálalas con: pip install " + " ".join(missing_python_deps))
        return False

    # Node.js dependencies (opcionales)
    node_deps = [
        ("eslint", "npx eslint --version"),
        ("markdownlint-cli2", "npx markdownlint-cli2 --version"),
        ("commitlint", "npx commitlint --version"),
        ("cspell", "npx cspell --version"),
    ]

    missing_node_deps = []
    for dep, cmd in node_deps:
        if not run_command(cmd, f"Verificando {dep}", check_exit_code=False):
            missing_node_deps.append(dep)

    if missing_node_deps:
        print(
            f"\n⚠️ Dependencias opcionales de Node.js faltantes: {', '.join(missing_node_deps)}"
        )
        print("💡 Instálalas con: npm install")
        print("   (Son opcionales, el pipeline puede continuar)")

    return True


def stage_validate():
    """Stage 1: Validate"""
    print("\n" + "=" * 60)
    print("🚀 STAGE 1: VALIDATE")
    print("=" * 60)

    # Validar estructura del curso
    if not run_command(
        "python scripts/validate_course.py --validate-only",
        "Validando estructura del curso",
    ):
        return False

    # Validar commits convencionales (si hay commits)
    if run_command(
        "git log --oneline -1",
        "Verificando historial de commits",
        check_exit_code=False,
    ):
        if not run_command(
            "npx commitlint --from HEAD~1 --to HEAD",
            "Validando commit convencional",
            check_exit_code=False,
        ):
            print("⚠️ Validación de commit falló, pero continuamos...")

    return True


def stage_lint():
    """Stage 2: Lint"""
    print("\n" + "=" * 60)
    print("🔍 STAGE 2: LINT")
    print("=" * 60)

    # Python linting
    success = True

    # Black
    if not run_command("black --check --diff .", "Verificando formato con black"):
        print("💡 Ejecuta 'black .' para formatear el código")
        success = False

    # isort
    if not run_command("isort --check-only --diff .", "Verificando imports con isort"):
        print("💡 Ejecuta 'isort .' para ordenar imports")
        success = False

    # flake8
    if not run_command(
        "flake8 --config=.flake8 --show-source --statistics", "Analizando con flake8"
    ):
        success = False

    # mypy
    if not run_command(
        "mypy --config-file=mypy.ini .",
        "Verificando tipos con mypy",
        check_exit_code=False,
    ):
        print("⚠️ mypy encontró problemas, pero continuamos...")

    # pylint
    if not run_command(
        "pylint --rcfile=.pylintrc **/*.py --output-format=text --score=y",
        "Analizando con pylint",
        check_exit_code=False,
    ):
        print("⚠️ pylint encontró problemas, pero continuamos...")

    # JavaScript (si existe)
    js_files = list(Path(".").rglob("*.js"))
    if js_files:
        if not run_command(
            "npx eslint **/*.js --ignore-pattern node_modules/",
            "Analizando JavaScript con ESLint",
            check_exit_code=False,
        ):
            print("⚠️ ESLint encontró problemas en JavaScript")

    # Markdown
    if not run_command(
        "npx markdownlint-cli2 '**/*.md' --ignore-pattern node_modules/",
        "Analizando Markdown",
        check_exit_code=False,
    ):
        print("⚠️ markdownlint encontró problemas, pero continuamos...")

    return success


def stage_test():
    """Stage 3: Test"""
    print("\n" + "=" * 60)
    print("🧪 STAGE 3: TEST")
    print("=" * 60)

    success = True

    # Unit tests con pytest
    test_paths = [
        "proyectos-practicos/01-calculadora-web/tests/",
        "tests/",
        "**/test_*.py",
    ]

    found_tests = False
    for test_path in test_paths:
        if Path(test_path).exists() or list(Path(".").rglob("test_*.py")):
            found_tests = True
            break

    if found_tests:
        if not run_command(
            "python -m pytest --verbose --tb=short --cov=. --cov-report=xml",
            "Ejecutando tests unitarios",
        ):
            success = False
    else:
        print("ℹ️ No se encontraron tests unitarios")

    # BDD tests con behave
    feature_files = list(Path(".").rglob("*.feature"))
    if feature_files:
        if not run_command(
            "behave --format=json -o behave-results.json",
            "Ejecutando tests BDD",
            check_exit_code=False,
        ):
            print("⚠️ Algunos tests BDD fallaron")
    else:
        print("ℹ️ No se encontraron archivos .feature para BDD")

    # Test de módulos individuales
    module_dirs = [
        d
        for d in Path(".").iterdir()
        if d.is_dir() and d.name.startswith("0") and d.name != "__pycache__"
    ]
    for module_dir in module_dirs:
        module_test = module_dir / "test_module.py"
        if module_test.exists():
            if not run_command(
                f"python -m pytest {module_test} -v",
                f"Testeando módulo {module_dir.name}",
                check_exit_code=False,
            ):
                print(f"⚠️ Tests del módulo {module_dir.name} fallaron")

    return success


def stage_security():
    """Stage 4: Security"""
    print("\n" + "=" * 60)
    print("🔒 STAGE 4: SECURITY")
    print("=" * 60)

    success = True

    # Bandit security analysis
    if not run_command(
        "bandit -r . -f json -o bandit-report.json",
        "Análisis de seguridad con bandit",
        check_exit_code=False,
    ):
        print("⚠️ Bandit encontró problemas de seguridad")
        success = False

    # Dependency vulnerability scan con pip-audit
    if not run_command(
        "pip-audit --format=json --output=pip-audit-report.json",
        "Verificando dependencias con pip-audit",
        check_exit_code=False,
    ):
        print("⚠️ pip-audit encontró vulnerabilidades en dependencias")

    return success


def stage_documentation():
    """Stage 5: Documentation"""
    print("\n" + "=" * 60)
    print("📚 STAGE 5: DOCUMENTATION")
    print("=" * 60)

    success = True

    # Spell check
    if not run_command(
        "npx cspell '**/*.md' '**/*.py' --config cspell.json",
        "Verificación ortográfica",
        check_exit_code=False,
    ):
        print("⚠️ Se encontraron errores ortográficos")

    # Validar que existan archivos README
    required_readmes = ["README.md"]
    for readme in required_readmes:
        if not Path(readme).exists():
            print(f"❌ Falta archivo {readme}")
            success = False

    return success


def stage_deploy():
    """Stage 6: Deploy"""
    print("\n" + "=" * 60)
    print("🚀 STAGE 6: DEPLOY")
    print("=" * 60)

    # Final validation
    if not run_command(
        "python scripts/validate_course.py", "Validación final del curso"
    ):
        return False

    print("✅ Deploy simulation completed")
    return True


def main():
    """Función principal"""
    print("🚀 INICIANDO PIPELINE DE CI/CD LOCAL")
    print("=" * 60)

    if not check_dependencies():
        print("\n❌ Faltan dependencias críticas. Abortando pipeline.")
        sys.exit(1)

    stages = [
        ("validate", stage_validate),
        ("lint", stage_lint),
        ("test", stage_test),
        ("security", stage_security),
        ("documentation", stage_documentation),
        ("deploy", stage_deploy),
    ]

    failed_stages = []

    for stage_name, stage_func in stages:
        try:
            if not stage_func():
                failed_stages.append(stage_name)
                print(f"\n❌ STAGE {stage_name.upper()} FAILED")
            else:
                print(f"\n✅ STAGE {stage_name.upper()} PASSED")
        except KeyboardInterrupt:
            print(f"\n⚠️ Pipeline interrumpido en stage {stage_name}")
            sys.exit(1)
        except Exception as e:
            print(f"\n❌ Error en stage {stage_name}: {e}")
            failed_stages.append(stage_name)

    # Resumen final
    print("\n" + "=" * 60)
    print("📊 RESUMEN DEL PIPELINE")
    print("=" * 60)

    total_stages = len(stages)
    passed_stages = total_stages - len(failed_stages)

    print(f"✅ Stages exitosos: {passed_stages}/{total_stages}")
    if failed_stages:
        print(f"❌ Stages fallidos: {', '.join(failed_stages)}")
        print("\n💡 Revisa los errores arriba y corrígelos antes de hacer commit")
        sys.exit(1)
    else:
        print("🎉 ¡Todos los stages pasaron exitosamente!")
        print("✅ El código está listo para commit y push")


if __name__ == "__main__":
    main()
