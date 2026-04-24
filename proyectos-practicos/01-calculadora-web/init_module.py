#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de inicialización automática para módulos del curso de Python.
Se asegura de que el ambiente virtual esté activo y las dependencias instaladas.
"""

import os
import sys
from pathlib import Path


def print_colored(message, color="white"):
    """Imprime mensajes con colores"""
    colors = {
        "red": "\033[91m",
        "green": "\033[92m",
        "yellow": "\033[93m",
        "blue": "\033[94m",
        "white": "\033[97m",
        "end": "\033[0m",
    }
    print(f"{colors.get(color, colors['white'])}{message}{colors['end']}")


def check_virtual_environment():
    """Verifica si estamos en un ambiente virtual"""
    return sys.prefix != sys.base_prefix


def find_project_root():
    """Busca el directorio raíz del proyecto (donde está venv)"""
    current = Path.cwd()
    while current != current.parent:
        if (current / "venv").exists() and (
            current / "scripts/setup_inicial.py"
        ).exists():
            return current
        current = current.parent
    return None


def main():
    """Función principal de inicialización"""
    print_colored("🐍 Inicializador de Módulo - Curso de Python", "blue")

    # Verificar si estamos en ambiente virtual
    if check_virtual_environment():
        print_colored("✅ Ambiente virtual activo", "green")
        print_colored("🚀 ¡Listo para programar!", "green")
        return

    # Buscar el directorio raíz del proyecto
    project_root = find_project_root()
    if not project_root:
        print_colored("❌ No se encontró el directorio raíz del proyecto", "red")
        print_colored("💡 Asegúrate de estar dentro del curso de Python", "yellow")
        return

    # Mostrar instrucciones para activar ambiente virtual
    venv_path = project_root / "venv"
    if venv_path.exists():
        print_colored("⚠️  Ambiente virtual no activo", "yellow")
        print_colored("Para activar el ambiente virtual:", "white")

        if os.name == "nt":  # Windows
            activate_cmd = f"{venv_path}\\Scripts\\activate"
            print_colored(f"   {activate_cmd}", "blue")
        else:  # Linux/Mac
            activate_cmd = f"source {venv_path}/bin/activate"
            print_colored(f"   {activate_cmd}", "blue")

        print_colored(
            "\n🔄 Ejecuta este comando y luego vuelve a ejecutar este script", "yellow"
        )
    else:
        print_colored("❌ No se encontró ambiente virtual", "red")
        print_colored("🛠️  Ejecuta el setup inicial:", "yellow")
        print_colored(f"   cd {project_root}", "blue")
        print_colored("   python scripts/setup_inicial.py", "blue")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print_colored("\n⚠️  Script interrumpido por el usuario", "yellow")
    except Exception as e:
        print_colored(f"❌ Error: {e}", "red")
