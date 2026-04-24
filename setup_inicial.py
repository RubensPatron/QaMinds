#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
===============================================
Setup Inicial - Curso de Python Completo
===============================================

Script automatizado para configurar el entorno de desarrollo completo
para el curso de Python, incluyendo todos los módulos del 1-8 y
proyectos prácticos.

Autor: Curso Python Automatizado
Fecha: 2026-04-23
Versión: 2.0.0
===============================================
"""

import os
import platform
import shutil
import subprocess
import sys
from typing import Dict, List, Tuple

# ===============================================
# UTF-8 EVERYWHERE
# ===============================================
# Activa Python UTF-8 Mode si el interprete aun no lo tiene puesto.
# Esto hace que todos los open() sin encoding, stdin/stdout/stderr y
# rutas del filesystem usen UTF-8 en lugar del locale del sistema
# (cp1252 en Windows suele romper emojis y acentos).
os.environ.setdefault("PYTHONUTF8", "1")
os.environ.setdefault("PYTHONIOENCODING", "utf-8")
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass

# ===============================================
# CONFIGURACIÓN GLOBAL
# ===============================================

PYTHON_MIN_VERSION = (3, 12)
COURSE_MODULES = [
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

REQUIRED_TOOLS = {
    "git": "Git para control de versiones",
    "python": "Python 3.12+ requerido",
    "pip": "Package manager de Python",
}

OPTIONAL_TOOLS = {
    "docker": "Containerización (opcional pero recomendado)",
    "node": "Node.js para herramientas adicionales",
    "java": "Java para Android Studio",
}

# ===============================================
# UTILIDADES DE SISTEMA
# ===============================================


class Colors:
    """Colores ANSI para terminal"""

    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"
    BOLD = "\033[1m"
    UNDERLINE = "\033[4m"
    END = "\033[0m"


def print_header(title: str) -> None:
    """Imprime un header decorado"""
    width = 60
    print(f"\n{Colors.CYAN}{'=' * width}")
    print(f"{title.center(width)}")
    print(f"{'=' * width}{Colors.END}\n")


def print_success(message: str) -> None:
    """Imprime mensaje de éxito"""
    print(f"{Colors.GREEN}✅ {message}{Colors.END}")


def print_error(message: str) -> None:
    """Imprime mensaje de error"""
    print(f"{Colors.RED}❌ {message}{Colors.END}")


def print_warning(message: str) -> None:
    """Imprime mensaje de advertencia"""
    print(f"{Colors.YELLOW}⚠️  {message}{Colors.END}")


def print_info(message: str) -> None:
    """Imprime mensaje informativo"""
    print(f"{Colors.BLUE}ℹ️  {message}{Colors.END}")


def run_command(command: List[str], capture_output: bool = False) -> Tuple[bool, str]:
    """Ejecuta un comando del sistema"""
    try:
        result = subprocess.run(
            command, capture_output=capture_output, text=True, check=True
        )
        return True, result.stdout if capture_output else ""
    except subprocess.CalledProcessError as e:
        return False, e.stderr if capture_output else str(e)
    except FileNotFoundError:
        return False, f"Comando no encontrado: {command[0]}"


# ===============================================
# VERIFICADORES DE SISTEMA
# ===============================================


def check_python_version() -> bool:
    """Verifica la versión de Python"""
    current_version = sys.version_info[:2]
    if current_version >= PYTHON_MIN_VERSION:
        print_success(f"Python {'.'.join(map(str, current_version))} ✓")
        return True
    else:
        print_error(
            f"Python {'.'.join(map(str, PYTHON_MIN_VERSION))}+ requerido, encontrado {'.'.join(map(str, current_version))}"
        )
        return False


def check_command_exists(command: str) -> bool:
    """Verifica si un comando existe en el sistema"""
    return shutil.which(command) is not None


def check_required_tools() -> Dict[str, bool]:
    """Verifica herramientas requeridas"""
    results = {}
    print_info("Verificando herramientas requeridas...")

    for tool, description in REQUIRED_TOOLS.items():
        exists = check_command_exists(tool)
        results[tool] = exists

        if exists:
            if tool == "python":
                # Verificar versión específica
                results[tool] = check_python_version()
            else:
                print_success(f"{tool}: {description} ✓")
        else:
            print_error(f"{tool}: {description} ❌")

    return results


def check_optional_tools() -> Dict[str, bool]:
    """Verifica herramientas opcionales"""
    results = {}
    print_info("Verificando herramientas opcionales...")

    for tool, description in OPTIONAL_TOOLS.items():
        exists = check_command_exists(tool)
        results[tool] = exists

        if exists:
            print_success(f"{tool}: {description} ✓")
        else:
            print_warning(f"{tool}: {description} (opcional)")

    return results


# ===============================================
# CONFIGURADORES DE ENTORNO
# ===============================================


def create_virtual_environment(venv_path: str = "venv") -> bool:
    """Crea un entorno virtual"""
    print_info(f"Creando entorno virtual en '{venv_path}'...")

    if os.path.exists(venv_path):
        print_warning(f"El entorno virtual '{venv_path}' ya existe")
        return True

    success, output = run_command([sys.executable, "-m", "venv", venv_path])

    if success:
        print_success(f"Entorno virtual creado: {venv_path}")
        return True
    else:
        print_error(f"Error creando entorno virtual: {output}")
        return False


def get_activation_script() -> str:
    """Retorna el script de activación según el OS"""
    system = platform.system().lower()

    if system == "windows":
        return "venv\\Scripts\\activate.bat"
    else:
        return "venv/bin/activate"


def ensure_virtual_environment(venv_path: str = "venv") -> bool:
    """Asegura que exista un ambiente virtual y está activo"""
    print_info("Verificando ambiente virtual...")

    # Verificar si estamos en un ambiente virtual
    in_venv = sys.prefix != sys.base_prefix

    if in_venv:
        print_success("✅ Ya estás en un ambiente virtual")
        return True

    # Si no hay ambiente virtual, verificar si existe la carpeta
    if os.path.exists(venv_path):
        print_info(f"📁 Ambiente virtual '{venv_path}' encontrado")
        print_warning("🔄 Para continuar, necesitas activar el ambiente virtual:")
        print(
            f"""
{Colors.CYAN}Ejecuta estos comandos y luego vuelve a ejecutar el script:

{Colors.YELLOW}# Activar ambiente virtual
{get_activation_script()}

# Ejecutar setup nuevamente
python setup_inicial.py{Colors.END}
"""
        )
        return False

    # Crear nuevo ambiente virtual
    print_info(f"📦 Creando nuevo ambiente virtual '{venv_path}'...")
    success = create_virtual_environment(venv_path)

    if success:
        print_success(f"✅ Ambiente virtual '{venv_path}' creado correctamente")
        print(
            f"""
{Colors.CYAN}🎉 ¡Ambiente virtual listo!

{Colors.YELLOW}SIGUIENTES PASOS:
1. Activa el ambiente virtual:
   {get_activation_script()}

2. Ejecuta el setup nuevamente:
   python setup_inicial.py

3. ¡Comienza a programar!{Colors.END}
"""
        )
        return False  # Retorna False para que el usuario active manualmente
    else:
        print_error("❌ Error creando ambiente virtual")
        return False


def install_requirements() -> bool:
    """Instala dependencias del requirements-master.txt"""
    print_info("Instalando dependencias principales...")

    # Verificar que estamos en un ambiente virtual
    in_venv = sys.prefix != sys.base_prefix

    if not in_venv:
        print_error("❌ NO SE DETECTÓ UN ENTORNO VIRTUAL ACTIVO")
        print_error(
            "🚫 Este error no debería ocurrir si ejecutaste el setup correctamente"
        )
        return False

    # Actualizar pip primero
    print_info("Actualizando pip...")
    success, _ = run_command(
        [sys.executable, "-m", "pip", "install", "--upgrade", "pip"]
    )

    if not success:
        print_warning("No se pudo actualizar pip, continuando...")

    # Instalar dependencias
    if os.path.exists("requirements-master.txt"):
        success, output = run_command(
            [sys.executable, "-m", "pip", "install", "-r", "requirements-master.txt"]
        )

        if success:
            print_success("Dependencias instaladas correctamente")
            return True
        else:
            print_error(f"Error instalando dependencias: {output}")
            return False
    else:
        print_error("Archivo requirements-master.txt no encontrado")
        return False


def setup_pre_commit() -> bool:
    """Configura pre-commit hooks"""
    print_info("Configurando pre-commit hooks...")

    # Verificar si estamos en un repositorio git
    if not os.path.exists(".git"):
        print_warning("No se detectó repositorio git. Pre-commit requiere git.")
        return False

    # Instalar hooks
    success, output = run_command([sys.executable, "-m", "pre_commit", "install"])

    if success:
        print_success("Pre-commit hooks configurados")
        return True
    else:
        print_error(f"Error configurando pre-commit: {output}")
        return False


def create_dev_environment_file() -> bool:
    """Crea archivo de variables de entorno para desarrollo"""
    print_info("Creando archivo de configuración de desarrollo...")

    env_content = """# ===============================================
# Variables de Entorno - Desarrollo
# ===============================================

# Python
PYTHONPATH=.
PYTHON_ENV=development

# Flask (para proyectos web)
FLASK_ENV=development
FLASK_DEBUG=True
FLASK_APP=app.py

# Testing
TESTING=False
TEST_DATABASE_URL=sqlite:///test.db

# Appium (para mobile testing)
APPIUM_HOST=localhost
APPIUM_PORT=4723

# Android
ANDROID_HOME=/path/to/android/sdk
JAVA_HOME=/path/to/java

# CI/CD
CI_DEBUG_TRACE=false

# Logging
LOG_LEVEL=INFO
LOG_FORMAT=%(asctime)s - %(name)s - %(levelname)s - %(message)s

# ===============================================
# NOTAS:
# - Copia este archivo a .env en cada proyecto
# - Ajusta las rutas según tu sistema
# - No commitees archivos .env con datos sensibles
# ===============================================
"""

    try:
        with open(".env.example", "w", encoding="utf-8") as f:
            f.write(env_content)

        print_success("Archivo .env.example creado")
        return True
    except Exception as e:
        print_error(f"Error creando .env.example: {e}")
        return False


# ===============================================
# VERIFICADORES DE MÓDULOS
# ===============================================


def verify_course_structure() -> Dict[str, bool]:
    """Verifica la estructura de directorios del curso"""
    print_info("Verificando estructura del curso...")

    results = {}

    for module in COURSE_MODULES:
        exists = os.path.exists(module)
        results[module] = exists

        if exists:
            print_success(f"Módulo {module} ✓")
        else:
            print_warning(f"Módulo {module} no encontrado")

    return results


def check_module_completeness() -> Dict[str, Dict[str, bool]]:
    """Verifica que cada módulo tenga sus archivos esenciales"""
    print_info("Verificando completitud de módulos...")

    essential_files = ["README.md", "requirements.txt"]
    results = {}

    for module in COURSE_MODULES:
        if os.path.exists(module):
            module_files = {}

            for file in essential_files:
                file_path = os.path.join(module, file)
                exists = os.path.exists(file_path)
                module_files[file] = exists

            results[module] = module_files
        else:
            results[module] = {file: False for file in essential_files}

    return results


# ===============================================
# INSTALADORES ESPECÍFICOS
# ===============================================


def install_android_tools_info() -> None:
    """Muestra información para instalar herramientas de Android"""
    print_header("Configuración de Android (Módulo 8)")

    print(
        f"""
{Colors.CYAN}Para completar la configuración de Android Studio:

1. 📱 Descargar Android Studio:
   https://developer.android.com/studio

2. ⚙️  Configurar variables de entorno:
   - ANDROID_HOME: Ruta al SDK de Android
   - JAVA_HOME: Ruta a JDK 8+

3. 🔧 Instalar herramientas adicionales:
   - Android SDK Platform-Tools
   - Android SDK Build-Tools
   - Android Emulator

4. 📋 Verificar instalación:
   adb devices
   emulator -list-avds

{Colors.YELLOW}💡 Tip: El módulo 08-android-studio contiene
   instrucciones detalladas paso a paso.{Colors.END}
"""
    )


def install_appium_info() -> None:
    """Muestra información para instalar Appium"""
    print_header("Configuración de Appium (Módulo 7)")

    print(
        f"""
{Colors.CYAN}Para completar la configuración de Appium:

1. 📦 Instalar Node.js:
   https://nodejs.org/

2. 🔧 Instalar Appium globalmente:
   npm install -g appium

3. 🚗 Instalar drivers:
   appium driver install xcuitest    # iOS
   appium driver install uiautomator2 # Android

4. 🎛️  Instalar Appium Inspector (opcional):
   Descargar desde: https://appium.io/docs/en/

5. ✅ Verificar instalación:
   appium --version

{Colors.YELLOW}💡 Tip: El módulo 07-appium-mobile-testing
   incluye scripts de verificación automática.{Colors.END}
"""
    )


# ===============================================
# REPORTES Y DIAGNÓSTICOS
# ===============================================


def generate_setup_report(
    required_tools: Dict[str, bool],
    optional_tools: Dict[str, bool],
    course_structure: Dict[str, bool],
    venv_created: bool,
    deps_installed: bool,
    precommit_setup: bool,
) -> None:
    """Genera un reporte completo del setup"""
    print_header("REPORTE DE CONFIGURACIÓN")

    # Resumen general
    total_required = len(required_tools)
    required_ok = sum(required_tools.values())
    total_modules = len(COURSE_MODULES)
    modules_ok = sum(course_structure.values())

    print(
        f"""
{Colors.BOLD}📊 RESUMEN GENERAL{Colors.END}
├─ Herramientas requeridas: {required_ok}/{total_required} ✓
├─ Herramientas opcionales: {sum(optional_tools.values())}/{len(optional_tools)} ✓
├─ Módulos del curso: {modules_ok}/{total_modules} ✓
├─ Entorno virtual: {'✅' if venv_created else '❌'}
├─ Dependencias: {'✅' if deps_installed else '❌'}
└─ Pre-commit hooks: {'✅' if precommit_setup else '❌'}

"""
    )

    # Detalles por categoría
    print(f"{Colors.BOLD}🔧 HERRAMIENTAS REQUERIDAS{Colors.END}")
    for tool, status in required_tools.items():
        icon = "✅" if status else "❌"
        print(f"├─ {tool}: {icon}")

    print(f"\n{Colors.BOLD}🛠️  HERRAMIENTAS OPCIONALES{Colors.END}")
    for tool, status in optional_tools.items():
        icon = "✅" if status else "⚠️"
        print(f"├─ {tool}: {icon}")

    print(f"\n{Colors.BOLD}📚 MÓDULOS DEL CURSO{Colors.END}")
    for module, status in course_structure.items():
        icon = "✅" if status else "❌"
        print(f"├─ {module}: {icon}")

    # Estado general del sistema
    system_ready = required_ok == total_required and venv_created and deps_installed

    if system_ready:
        print(
            f"""
{Colors.GREEN}{Colors.BOLD}🎉 ¡SISTEMA LISTO PARA COMENZAR!{Colors.END}

Próximos pasos:
1. Activa tu entorno virtual: {get_activation_script()}
2. Comienza con el módulo 01-python-basico
3. Sigue la secuencia de módulos 1-8
4. Implementa los proyectos prácticos

{Colors.CYAN}¡Disfruta aprendiendo Python! 🐍{Colors.END}
"""
        )
    else:
        print(
            f"""
{Colors.YELLOW}{Colors.BOLD}⚠️  CONFIGURACIÓN INCOMPLETA{Colors.END}

Revisa los elementos marcados con ❌ arriba.
Consulta la documentación de cada módulo para instrucciones específicas.

{Colors.BLUE}💡 Puedes ejecutar este script nuevamente después de
   instalar las herramientas faltantes.{Colors.END}
"""
        )


# ===============================================
# FUNCIÓN PRINCIPAL
# ===============================================


def setup_main():
    """Función principal del setup"""
    print_header("🐍 SETUP INICIAL - CURSO DE PYTHON COMPLETO")

    print(
        f"""
{Colors.CYAN}Este script configurará automáticamente tu entorno
de desarrollo para el curso completo de Python.

Incluye configuración para:
• Módulos 1-8 (Básico → Intermedio → Avanzado)
• Proyectos prácticos integrados
• Testing BDD y mobile con Appium
• CI/CD con GitLab
• Herramientas de calidad de código{Colors.END}

{Colors.GREEN}✅ CONFIGURACIÓN AUTOMÁTICA DE AMBIENTE VIRTUAL
El script creará y configurará todo automáticamente.
¡No necesitas configurar nada manualmente!{Colors.END}

"""
    )

    # Confirmación del usuario
    response = input(f"{Colors.YELLOW}¿Continuar con el setup? (Y/n): {Colors.END}")
    if response.lower() == "n":
        print_info("Setup cancelado por el usuario")
        return

    # 1. Verificar herramientas del sistema
    print_header("1. VERIFICACIÓN DE HERRAMIENTAS")
    required_tools = check_required_tools()
    optional_tools = check_optional_tools()

    # Salir si faltan herramientas críticas
    if not all(required_tools.values()):
        print_error(
            "❌ Faltan herramientas requeridas. Por favor instálalas y vuelve a ejecutar el script."
        )
        return

    # 2. Verificar estructura del curso
    print_header("2. VERIFICACIÓN DE ESTRUCTURA")
    course_structure = verify_course_structure()
    check_module_completeness()

    # 3. Asegurar ambiente virtual (NUEVO FLUJO AUTOMÁTICO)
    print_header("3. CONFIGURACIÓN DE AMBIENTE VIRTUAL")
    venv_ready = ensure_virtual_environment()

    if not venv_ready:
        print_info("🔄 El setup continuará después de activar el ambiente virtual")
        return

    # 4. Instalar dependencias (solo si venv está activo)
    print_header("4. INSTALACIÓN DE DEPENDENCIAS")
    deps_installed = install_requirements()

    # 5. Configurar pre-commit
    print_header("5. CONFIGURACIÓN DE PRE-COMMIT")
    precommit_setup = setup_pre_commit()

    # 6. Crear archivos de configuración
    print_header("6. ARCHIVOS DE CONFIGURACIÓN")
    create_dev_environment_file()

    # 7. Información de herramientas adicionales
    print_header("7. HERRAMIENTAS ADICIONALES")
    install_android_tools_info()
    install_appium_info()

    # 8. Generar reporte final
    generate_setup_report(
        required_tools=required_tools,
        optional_tools=optional_tools,
        course_structure=course_structure,
        venv_created=venv_ready,
        deps_installed=deps_installed,
        precommit_setup=precommit_setup,
    )


if __name__ == "__main__":
    try:
        setup_main()
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}⚠️  Setup interrumpido por el usuario{Colors.END}")
        sys.exit(1)
    except Exception as e:
        print_error(f"Error inesperado: {e}")
        sys.exit(1)


if __name__ == "__main__":
    try:
        setup_main()
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}⚠️  Setup interrumpido por el usuario{Colors.END}")
        sys.exit(1)
    except Exception as e:
        print_error(f"Error inesperado: {e}")
        sys.exit(1)
