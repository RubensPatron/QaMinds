#!/usr/bin/env python3
# Task Manager Mobile - Module Initialization & Verification
# Verifica la configuración y dependencias del proyecto

import os
import subprocess
import sys
from pathlib import Path


def check_python_version():
    """Verificar versión de Python"""
    version = sys.version_info
    if version.major != 3 or version.minor < 12:
        print("❌ Se requiere Python 3.12 o superior")
        print(f"   Versión actual: {version.major}.{version.minor}.{version.micro}")
        return False

    print(f"✅ Python {version.major}.{version.minor}.{version.micro} - Compatible")
    return True


def check_virtual_environment():
    """Verificar ambiente virtual"""
    in_venv = hasattr(sys, "real_prefix") or (
        hasattr(sys, "base_prefix") and sys.base_prefix != sys.prefix
    )

    if not in_venv:
        print("⚠️  No se detectó ambiente virtual")
        print("   Recomendación: python -m venv venv && source venv/bin/activate")
        return False

    print("✅ Ambiente virtual activo")
    return True


def check_dependencies():
    """Verificar dependencias instaladas"""
    requirements_file = Path(__file__).parent / "requirements.txt"

    if not requirements_file.exists():
        print("❌ Archivo requirements.txt no encontrado")
        return False

    print("📦 Verificando dependencias...")

    # Dependencias críticas para verificar
    critical_deps = ["flask", "flask_sqlalchemy", "pytest", "behave", "appium"]

    missing_deps = []

    for dep in critical_deps:
        try:
            __import__(dep.replace("-", "_"))
            print(f"   ✅ {dep}")
        except ImportError:
            print(f"   ❌ {dep} - No instalado")
            missing_deps.append(dep)

    if missing_deps:
        print(f"\n❌ Faltan {len(missing_deps)} dependencias críticas")
        print("   Ejecutar: pip install -r requirements.txt")
        return False

    print("✅ Todas las dependencias críticas están instaladas")
    return True


def check_project_structure():
    """Verificar estructura del proyecto"""
    base_dir = Path(__file__).parent

    required_dirs = ["backend", "features", "tests", "mobile", "docs", "config"]

    required_files = [
        "backend/app.py",
        "backend/models.py",
        "backend/routes.py",
        "backend/database.py",
        "backend/utils.py",
        "requirements.txt",
        "README.md",
    ]

    print("📁 Verificando estructura del proyecto...")

    # Verificar directorios
    missing_dirs = []
    for dir_name in required_dirs:
        dir_path = base_dir / dir_name
        if dir_path.exists():
            print(f"   ✅ {dir_name}/")
        else:
            print(f"   ❌ {dir_name}/ - Faltante")
            missing_dirs.append(dir_name)

    # Verificar archivos
    missing_files = []
    for file_name in required_files:
        file_path = base_dir / file_name
        if file_path.exists():
            print(f"   ✅ {file_name}")
        else:
            print(f"   ❌ {file_name} - Faltante")
            missing_files.append(file_name)

    if missing_dirs or missing_files:
        print(
            f"\n❌ Estructura incompleta: {len(missing_dirs)} dirs,"
            f" {len(missing_files)} archivos faltantes"
        )
        return False

    print("✅ Estructura del proyecto completa")
    return True


def check_database():
    """Verificar configuración de base de datos"""
    db_file = Path(__file__).parent / "backend" / "task_manager.db"

    if db_file.exists():
        print("✅ Base de datos existe")
        print(f"   📍 Ubicación: {db_file}")
        return True
    else:
        print("⚠️  Base de datos no existe")
        print("   💡 Ejecutar: cd backend && python init_db.py")
        return False


def check_mobile_setup():
    """Verificar configuración para testing móvil"""
    print("📱 Verificando setup móvil...")

    # Verificar Android SDK (opcional)
    android_home = os.environ.get("ANDROID_HOME")
    if android_home:
        print(f"   ✅ ANDROID_HOME configurado: {android_home}")
    else:
        print("   ⚠️  ANDROID_HOME no configurado (requerido para testing móvil)")

    # Verificar ADB (opcional)
    try:
        result = subprocess.run(
            ["adb", "version"], capture_output=True, text=True, timeout=10
        )
        if result.returncode == 0:
            print("   ✅ ADB disponible")
        else:
            print("   ⚠️  ADB no funciona correctamente")
    except (subprocess.TimeoutExpired, FileNotFoundError):
        print("   ⚠️  ADB no encontrado (requerido para testing móvil)")

    # Verificar Appium (opcional)
    try:
        result = subprocess.run(
            ["appium", "--version"], capture_output=True, text=True, timeout=10
        )
        if result.returncode == 0:
            print("   ✅ Appium disponible")
        else:
            print("   ⚠️  Appium no funciona correctamente")
    except (subprocess.TimeoutExpired, FileNotFoundError):
        print("   ⚠️  Appium no encontrado (requerido para testing móvil)")

    print("💡 Para testing móvil completo, ver: ../08-android-studio/README.md")
    return True


def main():
    """Verificación completa del módulo"""
    print("🎯 Task Manager Mobile - Verificación de Módulo")
    print("=" * 55)

    checks = [
        ("Versión Python", check_python_version),
        ("Ambiente Virtual", check_virtual_environment),
        ("Dependencias", check_dependencies),
        ("Estructura Proyecto", check_project_structure),
        ("Base de Datos", check_database),
        ("Setup Móvil", check_mobile_setup),
    ]

    results = []

    for check_name, check_func in checks:
        print(f"\n🔍 {check_name}:")
        try:
            result = check_func()
            results.append((check_name, result))
        except Exception as e:
            print(f"   ❌ Error en verificación: {e}")
            results.append((check_name, False))

    # Resumen
    print("\n" + "=" * 55)
    print("📋 RESUMEN DE VERIFICACIÓN")
    print("=" * 55)

    passed = 0
    failed = 0

    for check_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {check_name}")
        if result:
            passed += 1
        else:
            failed += 1

    print(f"\n📊 Resultado: {passed} exitosas, {failed} fallidas")

    if failed == 0:
        print("\n🎉 ¡Módulo completamente configurado!")
        print("\n🚀 Próximos pasos:")
        print("   1. Inicializar BD: cd backend && python init_db.py")
        print("   2. Ejecutar API: cd backend && python app.py")
        print("   3. Ejecutar tests: pytest tests/ -v")
        print("   4. Ver documentación: README.md")
    else:
        print("\n⚠️  Configuración incompleta. Revisar elementos fallidos.")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
