#!/usr/bin/env python3
"""
Ejercicio Práctico: Gestión de Paquetes con pip
===============================================

Este ejercicio te guía a través de escenarios reales de gestión de paquetes.

Objetivos:
- Practicar comandos de pip
- Gestionar diferentes tipos de requirements
- Simular problemas comunes y resolverlos
"""

import os
import json
import subprocess
import sys
from pathlib import Path
from datetime import datetime

class EjercicioPip:
    """Simulador de escenarios de gestión de paquetes"""
    
    def __init__(self):
        self.proyecto_root = Path(__file__).parent
        self.ambientes_dir = self.proyecto_root / "ambientes_ejercicio"
        self.ambientes_dir.mkdir(exist_ok=True)
        
    def mostrar_menu(self):
        """Menú principal de ejercicios"""
        print("\n" + "="*60)
        print("📦 EJERCICIOS PRÁCTICOS DE PIP Y PAQUETES")
        print("="*60)
        print("1. Análisis de ambiente actual")
        print("2. Crear requirements múltiples")
        print("3. Simular conflicto de dependencias")
        print("4. Crear mini-paquete Python")
        print("5. Comparar ambientes diferentes")
        print("6. [AVANZADO] Usar pip-tools")
        print("7. Salir")
        
    def analizar_ambiente_actual(self):
        """Ejercicio 1: Analizar el ambiente Python actual"""
        print("\n🔍 EJERCICIO 1: Análisis del Ambiente Actual")
        print("-" * 50)
        
        # Información básica
        print("📋 Información del Sistema:")
        print(f"Python: {sys.version}")
        print(f"Ejecutable: {sys.executable}")
        
        # Listar paquetes instalados
        print("\n📦 Paquetes instalados:")
        try:
            result = subprocess.run([sys.executable, "-m", "pip", "list"], 
                                  capture_output=True, text=True)
            paquetes = result.stdout.strip().split('\n')[2:]  # Saltar headers
            
            print(f"Total de paquetes: {len(paquetes)}")
            print("\nPrimeros 10 paquetes:")
            for paquete in paquetes[:10]:
                print(f"  {paquete}")
            
            if len(paquetes) > 10:
                print(f"  ... y {len(paquetes) - 10} más")
                
        except subprocess.CalledProcessError as e:
            print(f"❌ Error ejecutando pip list: {e}")
        
        # Generar requirements actual
        print("\n💾 Generando requirements del ambiente actual...")
        try:
            result = subprocess.run([sys.executable, "-m", "pip", "freeze"], 
                                  capture_output=True, text=True)
            
            requirements_path = self.ambientes_dir / "ambiente_actual_requirements.txt"
            with open(requirements_path, 'w') as f:
                f.write(f"# Requirements generados el {datetime.now()}\n")
                f.write(f"# Python {sys.version.split()[0]}\n\n")
                f.write(result.stdout)
            
            print(f"✅ Requirements guardados en: {requirements_path}")
            
        except Exception as e:
            print(f"❌ Error generando requirements: {e}")
        
        # Verificar paquetes específicos
        paquetes_comunes = ['pip', 'setuptools', 'wheel']
        print(f"\n🔍 Verificando paquetes comunes: {', '.join(paquetes_comunes)}")
        
        for paquete in paquetes_comunes:
            try:
                result = subprocess.run([sys.executable, "-m", "pip", "show", paquete],
                                      capture_output=True, text=True)
                if result.returncode == 0:
                    lines = result.stdout.split('\n')
                    version_line = [l for l in lines if l.startswith('Version:')]
                    version = version_line[0].split(': ')[1] if version_line else 'Unknown'
                    print(f"  ✅ {paquete}: {version}")
                else:
                    print(f"  ❌ {paquete}: No instalado")
            except Exception as e:
                print(f"  ❓ {paquete}: Error verificando - {e}")
        
        input("\nPresiona Enter para continuar...")
    
    def crear_requirements_multiples(self):
        """Ejercicio 2: Crear diferentes tipos de requirements"""
        print("\n📄 EJERCICIO 2: Requirements Múltiples")
        print("-" * 50)
        
        # Crear estructura de requirements
        req_dir = self.ambientes_dir / "requirements"
        req_dir.mkdir(exist_ok=True)
        
        # Base requirements
        base_content = """# requirements/base.txt - Dependencias básicas del proyecto
# Web framework
flask>=2.3.0
requests>=2.28.0

# Database
sqlalchemy>=1.4.0

# Utilities
python-dateutil>=2.8.0
click>=8.1.0
"""
        
        # Development requirements
        dev_content = """# requirements/development.txt - Para desarrollo local
-r base.txt

# Testing
pytest>=7.4.0
pytest-cov>=4.1.0
pytest-mock>=3.8.0

# Code quality
black>=22.0.0
flake8>=5.0.0
mypy>=0.991

# Development tools
jupyter>=1.0.0
ipython>=8.5.0

# Debugging
pdb++>=0.10.0
"""
        
        # Production requirements
        prod_content = """# requirements/production.txt - Para servidor de producción
-r base.txt

# WSGI server
gunicorn>=20.1.0

# Database drivers
psycopg2-binary>=2.9.0

# Monitoring
sentry-sdk>=1.9.0

# Performance
redis>=4.3.0
"""
        
        # Testing requirements
        test_content = """# requirements/testing.txt - Para CI/CD y testing
-r base.txt

# Testing frameworks
pytest>=7.4.0
pytest-cov>=4.1.0
pytest-xdist>=2.5.0  # Parallel tests
pytest-html>=3.1.0   # HTML reports

# BDD Testing
behave>=1.2.6

# Mobile testing
selenium>=4.0.0
appium-python-client>=2.6.0

# API testing
requests-mock>=1.9.0
responses>=0.21.0
"""
        
        # Escribir archivos
        archivos = {
            'base.txt': base_content,
            'development.txt': dev_content, 
            'production.txt': prod_content,
            'testing.txt': test_content
        }
        
        print("📝 Creando archivos de requirements:")
        for archivo, contenido in archivos.items():
            path = req_dir / archivo
            with open(path, 'w') as f:
                f.write(contenido)
            print(f"  ✅ {archivo}")
        
        # Crear requirements.txt principal
        main_req = self.ambientes_dir / "requirements.txt"
        with open(main_req, 'w') as f:
            f.write("# requirements.txt - Requirements principales\n")
            f.write("# Para desarrollo: pip install -r requirements/development.txt\n")
            f.write("# Para producción: pip install -r requirements/production.txt\n")
            f.write("# Para testing: pip install -r requirements/testing.txt\n\n")
            f.write("-r requirements/base.txt\n")
        
        print(f"\n📋 Estructura creada en: {req_dir}")
        print("📝 Archivos creados:")
        print("  - base.txt           (dependencias básicas)")
        print("  - development.txt    (desarrollo local)")
        print("  - production.txt     (servidor producción)")
        print("  - testing.txt        (CI/CD y testing)")
        
        print("\n💡 Comandos para usar:")
        print(f"  pip install -r {req_dir}/development.txt")
        print(f"  pip install -r {req_dir}/production.txt")
        print(f"  pip install -r {req_dir}/testing.txt")
        
        input("\nPresiona Enter para continuar...")
    
    def simular_conflicto_dependencias(self):
        """Ejercicio 3: Simular y resolver conflicto de dependencias"""
        print("\n⚠️  EJERCICIO 3: Conflicto de Dependencias")
        print("-" * 50)
        
        # Crear requirements conflictivos
        conflicto_path = self.ambientes_dir / "requirements_conflicto.txt"
        
        conflicto_content = """# requirements_conflicto.txt - Simulando conflictos
# Este archivo contiene dependencias que pueden generar conflictos

# Versiones específicas que pueden entrar en conflicto
django==3.2.0        # Versión específica antigua
django==4.1.0        # ¡Conflicto! Dos versiones del mismo paquete

# Dependencias incompatibles
requests>=2.28.0
urllib3==1.26.0      # requests necesita urllib3 pero versión incompatible

# Versiones muy restrictivas
numpy==1.20.0
pandas>=1.5.0        # pandas puede necesitar numpy más nuevo

# Python version conflicts (simulado)
# Algunos paquetes solo funcionan con Python 3.9+
typing-extensions>=4.0.0; python_version<"3.8"
"""
        
        with open(conflicto_path, 'w') as f:
            f.write(conflicto_content)
        
        print(f"📄 Archivo con conflictos creado: {conflicto_path}")
        
        # Crear archivo corregido
        corregido_path = self.ambientes_dir / "requirements_corregido.txt"
        
        corregido_content = """# requirements_corregido.txt - Conflictos resueltos
# Este archivo muestra cómo resolver los conflictos anteriores

# ✅ Una sola versión de Django
django>=4.1.0,<5.0.0  # Rango compatible

# ✅ Dependencias compatibles
requests>=2.28.0       # requests manejará urllib3 automáticamente

# ✅ Versiones flexibles
numpy>=1.20.0         # Permite versiones más nuevas
pandas>=1.5.0         # Compatible con numpy flexible

# ✅ Conditional dependencies (para diferentes Python versions)
typing-extensions>=4.0.0; python_version<"3.8"

# ✅ Comentarios explicativos
sqlalchemy>=1.4.0     # Base de datos ORM
pytest>=7.4.0         # Testing framework - compatible con todas las versiones anteriores
"""
        
        with open(corregido_path, 'w') as f:
            f.write(corregido_content)
        
        print(f"📄 Archivo corregido creado: {corregido_path}")
        
        print("\n🔍 Tipos de conflictos comunes:")
        print("1. 📦 Múltiples versiones del mismo paquete")
        print("2. 🔗 Dependencias incompatibles entre paquetes")
        print("3. 🐍 Versiones Python incompatibles")
        print("4. 📌 Versiones muy restrictivas")
        
        print("\n🛠️  Estrategias de resolución:")
        print("✅ Usar rangos de versiones en lugar de versiones exactas")
        print("✅ Verificar compatibilidad con 'pip check'")
        print("✅ Usar herramientas como pip-tools para resolver automáticamente")
        print("✅ Leer documentación de paquetes para incompatibilidades conocidas")
        
        # Simular verificación
        print("\n🧪 Simulando verificación de dependencias:")
        print("$ pip check")
        print("⚠️  django 3.2.0 y django 4.1.0 tienen conflicto")
        print("⚠️  urllib3 1.26.0 incompatible con requests>=2.28.0")
        print("✅ Después de corrección: No conflicts found.")
        
        input("\nPresiona Enter para continuar...")
    
    def crear_mini_paquete(self):
        """Ejercicio 4: Crear un mini paquete Python"""
        print("\n📦 EJERCICIO 4: Crear Mini-Paquete Python")
        print("-" * 50)
        
        # Crear estructura del paquete
        paquete_dir = self.ambientes_dir / "mi_calculadora"
        paquete_dir.mkdir(exist_ok=True)
        
        src_dir = paquete_dir / "src" / "mi_calculadora" 
        src_dir.mkdir(parents=True, exist_ok=True)
        
        tests_dir = paquete_dir / "tests"
        tests_dir.mkdir(exist_ok=True)
        
        print("📁 Creando estructura del paquete...")
        
        # __init__.py
        init_content = '''"""
Mi Calculadora - Un paquete Python simple
=========================================

Un paquete de ejemplo que implementa operaciones básicas de calculadora.
"""

__version__ = "0.1.0"
__author__ = "Tu Nombre"

from .calculator import Calculator

__all__ = ["Calculator"]
'''
        
        # calculator.py
        calc_content = '''"""
Módulo principal de calculadora
"""

class Calculator:
    """Calculadora con operaciones básicas"""
    
    def __init__(self):
        self.history = []
    
    def add(self, a, b):
        """Suma dos números"""
        result = a + b
        self.history.append(f"{a} + {b} = {result}")
        return result
    
    def subtract(self, a, b):
        """Resta dos números"""
        result = a - b
        self.history.append(f"{a} - {b} = {result}")
        return result
    
    def multiply(self, a, b):
        """Multiplica dos números"""
        result = a * b
        self.history.append(f"{a} × {b} = {result}")
        return result
    
    def divide(self, a, b):
        """Divide dos números"""
        if b == 0:
            raise ValueError("No se puede dividir por cero")
        result = a / b
        self.history.append(f"{a} ÷ {b} = {result}")
        return result
    
    def get_history(self):
        """Obtiene el historial de operaciones"""
        return self.history.copy()
    
    def clear_history(self):
        """Limpia el historial"""
        self.history.clear()
'''
        
        # test_calculator.py
        test_content = '''"""
Tests para el módulo calculadora
"""
import pytest
from mi_calculadora import Calculator

def test_calculator_add():
    calc = Calculator()
    assert calc.add(2, 3) == 5
    assert calc.add(-1, 1) == 0

def test_calculator_subtract():
    calc = Calculator()
    assert calc.subtract(5, 3) == 2
    assert calc.subtract(0, 1) == -1

def test_calculator_multiply():
    calc = Calculator()
    assert calc.multiply(4, 3) == 12
    assert calc.multiply(-2, 3) == -6

def test_calculator_divide():
    calc = Calculator()
    assert calc.divide(6, 2) == 3
    assert calc.divide(5, 2) == 2.5

def test_calculator_divide_by_zero():
    calc = Calculator()
    with pytest.raises(ValueError, match="No se puede dividir por cero"):
        calc.divide(5, 0)

def test_calculator_history():
    calc = Calculator()
    calc.add(2, 3)
    calc.multiply(4, 5)
    
    history = calc.get_history()
    assert len(history) == 2
    assert "2 + 3 = 5" in history
    assert "4 × 5 = 20" in history
    
    calc.clear_history()
    assert len(calc.get_history()) == 0
'''
        
        # pyproject.toml
        pyproject_content = '''[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "mi-calculadora"
version = "0.1.0"
description = "Una calculadora simple de ejemplo"
authors = [
    {name = "Tu Nombre", email = "tu@email.com"}
]
readme = "README.md"
license = {text = "MIT"}
requires-python = ">=3.8"
dependencies = []

[project.optional-dependencies]
dev = [
    "pytest>=7.4.0",
    "black>=22.0.0",
    "flake8>=5.0.0"
]

[project.urls]
Repository = "https://github.com/tuusuario/mi-calculadora"

[tool.black]
line-length = 88

[tool.pytest.ini_options]
testpaths = ["tests"]
'''
        
        # README.md
        readme_content = '''# Mi Calculadora

Una simple calculadora Python como ejemplo de paquete.

## Instalación

```bash
pip install .
```

## Uso

```python
from mi_calculadora import Calculator

calc = Calculator()
result = calc.add(2, 3)
print(result)  # 5

# Ver historial
print(calc.get_history())
```

## Desarrollo

```bash
# Instalar en modo desarrollo
pip install -e ".[dev]"

# Ejecutar tests
pytest

# Formatear código
black src/
```
'''
        
        # Escribir archivos
        archivos = {
            src_dir / "__init__.py": init_content,
            src_dir / "calculator.py": calc_content,
            tests_dir / "test_calculator.py": test_content,
            paquete_dir / "pyproject.toml": pyproject_content,
            paquete_dir / "README.md": readme_content
        }
        
        for path, content in archivos.items():
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)
        
        print("✅ Estructura del paquete creada:")
        print(f"📁 {paquete_dir}")
        print("├── src/")
        print("│   └── mi_calculadora/")
        print("│       ├── __init__.py")
        print("│       └── calculator.py")
        print("├── tests/")
        print("│   └── test_calculator.py")
        print("├── pyproject.toml")
        print("└── README.md")
        
        print(f"\n🧪 Para probar el paquete:")
        print(f"cd {paquete_dir}")
        print("pip install -e .")
        print("python -c \"from mi_calculadora import Calculator; c = Calculator(); print(c.add(2,3))\"")
        
        input("\nPresiona Enter para continuar...")
    
    def comparar_ambientes(self):
        """Ejercicio 5: Comparar diferentes ambientes"""
        print("\n🔄 EJERCICIO 5: Comparar Ambientes")
        print("-" * 50)
        
        # Crear datos simulados de comparación
        ambientes = {
            "desarrollo": {
                "python": "3.9.7",
                "paquetes": [
                    "flask==2.3.2",
                    "pytest==7.4.0",
                    "black==22.0.0",
                    "requests==2.28.0",
                    "jupyter==1.0.0"
                ]
            },
            "testing": {
                "python": "3.9.7",
                "paquetes": [
                    "flask==2.3.2",
                    "pytest==7.4.0",
                    "requests==2.28.0",
                    "behave==1.2.6",
                    "selenium==4.0.0"
                ]
            },
            "produccion": {
                "python": "3.9.7",
                "paquetes": [
                    "flask==2.3.2",
                    "requests==2.28.0",
                    "gunicorn==20.1.0",
                    "psycopg2-binary==2.9.0"
                ]
            }
        }
        
        # Guardar comparación
        comparacion_path = self.ambientes_dir / "comparacion_ambientes.json"
        with open(comparacion_path, 'w') as f:
            json.dump(ambientes, f, indent=2)
        
        print("📊 Comparación de ambientes:")
        print()
        
        # Mostrar comparación
        for ambiente, datos in ambientes.items():
            print(f"🔍 {ambiente.upper()}:")
            print(f"  Python: {datos['python']}")
            print(f"  Paquetes ({len(datos['paquetes'])}):")
            for paquete in datos['paquetes']:
                print(f"    - {paquete}")
            print()
        
        # Análisis de diferencias
        print("📈 ANÁLISIS DE DIFERENCIAS:")
        
        # Paquetes comunes
        dev_pkgs = set(p.split('==')[0] for p in ambientes['desarrollo']['paquetes'])
        test_pkgs = set(p.split('==')[0] for p in ambientes['testing']['paquetes'])
        prod_pkgs = set(p.split('==')[0] for p in ambientes['produccion']['paquetes'])
        
        comunes = dev_pkgs & test_pkgs & prod_pkgs
        
        print(f"✅ Paquetes en todos los ambientes: {', '.join(comunes)}")
        print(f"🔧 Solo en desarrollo: {', '.join(dev_pkgs - test_pkgs - prod_pkgs)}")
        print(f"🧪 Solo en testing: {', '.join(test_pkgs - dev_pkgs - prod_pkgs)}")
        print(f"🚀 Solo en producción: {', '.join(prod_pkgs - dev_pkgs - test_pkgs)}")
        
        print(f"\n💾 Comparación guardada en: {comparacion_path}")
        
        input("\nPresiona Enter para continuar...")
    
    def usar_pip_tools(self):
        """Ejercicio 6: Demostración de pip-tools"""
        print("\n🔧 EJERCICIO 6: pip-tools (Avanzado)")
        print("-" * 50)
        
        # Crear requirements.in de ejemplo
        req_in_path = self.ambientes_dir / "requirements.in"
        req_in_content = """# requirements.in - Dependencias de alto nivel
# Web framework
flask

# HTTP requests
requests

# Database
sqlalchemy

# CLI tools
click
"""
        
        with open(req_in_path, 'w') as f:
            f.write(req_in_content)
        
        # Simular requirements.txt compilado
        req_txt_path = self.ambientes_dir / "requirements.txt"
        req_txt_content = """#
# This file is autogenerated by pip-compile with python 3.9
# To update, run:
#
#    pip-compile requirements.in
#
blinker==1.6.2
    # via flask
click==8.1.7
    # via flask
flask==2.3.3
    # via -r requirements.in
greenlet==2.0.2
    # via sqlalchemy
itsdangerous==2.1.2
    # via flask
jinja2==3.1.2
    # via flask
markupsafe==2.1.3
    # via jinja2
requests==2.31.0
    # via -r requirements.in
sqlalchemy==2.0.21
    # via -r requirements.in
typing-extensions==4.7.1
    # via sqlalchemy
urllib3==2.0.4
    # via requests
werkzeug==2.3.7
    # via flask
"""
        
        with open(req_txt_path, 'w') as f:
            f.write(req_txt_content)
        
        print("📝 Ejemplo de pip-tools:")
        print()
        print(f"📄 requirements.in (creado):")
        print("  - Dependencias de alto nivel")
        print("  - Sin versiones específicas")
        print("  - Fácil de mantener")
        
        print(f"\n📄 requirements.txt (simulado):")
        print("  - Versiones exactas de todas las dependencias")
        print("  - Incluye sub-dependencias")
        print("  - Reproducible en cualquier ambiente")
        
        print("\n🔧 Comandos de pip-tools:")
        print("# Instalar pip-tools")
        print("pip install pip-tools")
        print()
        print("# Compilar requirements.in → requirements.txt")
        print("pip-compile requirements.in")
        print()
        print("# Actualizar todas las dependencias")
        print("pip-compile --upgrade requirements.in")
        print()
        print("# Sincronizar ambiente con requirements.txt")
        print("pip-sync requirements.txt")
        print()
        print("# Actualizar solo un paquete")
        print("pip-compile --upgrade-package flask requirements.in")
        
        print("\n✅ Beneficios de pip-tools:")
        print("  - Separación entre dependencias directas e indirectas")
        print("  - Builds reproducibles")  
        print("  - Actualizaciones controladas")
        print("  - Resolución automática de conflictos")
        
        print(f"\n📁 Archivos creados:")
        print(f"  - {req_in_path}")
        print(f"  - {req_txt_path}")
        
        input("\nPresiona Enter para continuar...")
    
    def run(self):
        """Ejecutar el sistema de ejercicios"""
        ejercicios = {
            '1': self.analizar_ambiente_actual,
            '2': self.crear_requirements_multiples,
            '3': self.simular_conflicto_dependencias,
            '4': self.crear_mini_paquete,
            '5': self.comparar_ambientes,
            '6': self.usar_pip_tools
        }
        
        while True:
            self.mostrar_menu()
            opcion = input("\nElige una opción (1-7): ").strip()
            
            if opcion == '7':
                print("\n👋 ¡Hasta luego!")
                break
            elif opcion in ejercicios:
                ejercicios[opcion]()
            else:
                print("❌ Opción no válida")

if __name__ == "__main__":
    print("🚀 Iniciando ejercicios de pip y paquetes...")
    print("📚 Módulo 3: Gestión profesional de paquetes Python")
    print("🎯 6 ejercicios prácticos para dominar pip y el ecosistema PyPI")
    
    ejercicio = EjercicioPip()
    
    try:
        ejercicio.run()
    except KeyboardInterrupt:
        print("\n\n⏹️  Ejercicios cancelados por el usuario")
        print("👋 ¡Hasta la próxima! Los archivos creados se mantienen para tu referencia")
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")
        print("📧 Por favor reporta este error para que podamos mejorarlo")