"""
Ejercicios Prácticos: Pre-commit y Linting
==========================================

Ejercicios interactivos para aprender a configurar y usar pre-commit hooks,
linters y herramientas de calidad de código en Python.

Objetivos:
- Configurar pre-commit hooks desde cero
- Implementar linters automáticos
- Crear configuraciones personalizadas
- Integrar herramientas de calidad
- Automatizar validaciones de código
"""

import os
import sys
import subprocess
import json
import yaml
from pathlib import Path
from typing import Dict, List, Optional, Tuple
import tempfile
import shutil

class EjerciciosPreCommit:
    """Clase principal para ejercicios de pre-commit y linting"""
    
    def __init__(self):
        self.proyecto_actual = Path.cwd()
        self.ejercicios_completados = []
        
    def mostrar_menu(self):
        """Muestra el menú principal de ejercicios"""
        print("\n" + "="*70)
        print("🔧 EJERCICIOS PRÁCTICOS: PRE-COMMIT Y LINTING")
        print("="*70)
        print("📚 EJERCICIOS BÁSICOS:")
        print("  1. Configurar Pre-commit Básico")
        print("  2. Configurar Black (Formateo)")
        print("  3. Configurar Flake8 (Linting)")
        print("  4. Configurar isort (Imports)")
        
        print("\n🔬 EJERCICIOS AVANZADOS:")
        print("  5. Configurar MyPy (Type Checking)")
        print("  6. Configurar Bandit (Security)")
        print("  7. Configuración Completa")
        print("  8. Integración con CI/CD")
        
        print("\n🛠️ HERRAMIENTAS:")
        print("  9. Verificar Configuración")
        print("  10. Generar Reporte de Calidad")
        print("  11. Troubleshooting")
        print("  12. Ver Ejercicios Completados")
        
        print("\n🚪 0. Salir")
        print("="*70)
    
    def ejecutar_ejercicio(self, opcion: str):
        """Ejecuta el ejercicio seleccionado"""
        ejercicios = {
            '1': self.ejercicio_1_precommit_basico,
            '2': self.ejercicio_2_black_formateo,
            '3': self.ejercicio_3_flake8_linting,
            '4': self.ejercicio_4_isort_imports,
            '5': self.ejercicio_5_mypy_typing,
            '6': self.ejercicio_6_bandit_security,
            '7': self.ejercicio_7_configuracion_completa,
            '8': self.ejercicio_8_integracion_ci,
            '9': self.verificar_configuracion,
            '10': self.generar_reporte_calidad,
            '11': self.troubleshooting,
            '12': self.mostrar_completados,
        }
        
        if opcion in ejercicios:
            try:
                ejercicios[opcion]()
            except Exception as e:
                print(f"❌ Error ejecutando ejercicio: {e}")
        else:
            print("❌ Opción no válida")
    
    def ejercicio_1_precommit_basico(self):
        """Ejercicio 1: Configurar pre-commit básico"""
        print("\n🎯 EJERCICIO 1: CONFIGURAR PRE-COMMIT BÁSICO")
        print("="*60)
        
        # Paso 1: Verificar instalación
        print("\n📋 Paso 1: Verificar instalación de pre-commit")
        
        if not self._verificar_comando("pre-commit"):
            print("❌ Pre-commit no está instalado")
            instalar = input("¿Quieres instalarlo ahora? (s/n): ").lower()
            
            if instalar == 's':
                if self._ejecutar_comando("pip install pre-commit"):
                    print("✅ Pre-commit instalado correctamente")
                else:
                    print("❌ Error instalando pre-commit")
                    return
            else:
                print("⚠️ Pre-commit es necesario para continuar")
                return
        else:
            print("✅ Pre-commit ya está instalado")
        
        # Paso 2: Crear proyecto de ejemplo
        print("\n📋 Paso 2: Crear proyecto de ejemplo")
        proyecto_demo = Path("demo-precommit")
        
        if proyecto_demo.exists():
            shutil.rmtree(proyecto_demo)
        
        proyecto_demo.mkdir()
        os.chdir(proyecto_demo)
        
        # Inicializar git
        self._ejecutar_comando("git init")
        
        # Crear archivo Python de ejemplo con errores
        codigo_malo = '''import os , sys
def mala_funcion( x,y ):
    if x>0:
        resultado=x*y
        return resultado
    else:return 0

class MiClase:
    def __init__(self,valor):
        self.valor=valor
    def procesar(self):
        if self.valor>0:return self.valor*2
        return 0
'''
        
        (proyecto_demo / "ejemplo.py").write_text(codigo_malo)
        
        # Paso 3: Crear configuración básica de pre-commit
        print("\n📋 Paso 3: Crear configuración básica")
        
        config_basica = {
            'repos': [
                {
                    'repo': 'https://github.com/pre-commit/pre-commit-hooks',
                    'rev': 'v4.4.0',
                    'hooks': [
                        {'id': 'trailing-whitespace'},
                        {'id': 'end-of-file-fixer'},
                        {'id': 'check-yaml'},
                        {'id': 'check-json'},
                        {'id': 'check-merge-conflict'},
                    ]
                }
            ]
        }
        
        with open(".pre-commit-config.yaml", "w") as f:
            yaml.dump(config_basica, f, default_flow_style=False)
        
        print(f"✅ Creado .pre-commit-config.yaml")
        
        # Paso 4: Instalar hooks
        print("\n📋 Paso 4: Instalar pre-commit hooks")
        
        if self._ejecutar_comando("pre-commit install"):
            print("✅ Pre-commit hooks instalados")
        else:
            print("❌ Error instalando hooks")
            return
        
        # Paso 5: Probar hooks
        print("\n📋 Paso 5: Probar hooks")
        
        # Añadir archivos y hacer commit
        self._ejecutar_comando("git add .")
        
        resultado = self._ejecutar_comando_con_output("git commit -m 'Initial commit'")
        
        if "failed" in resultado.lower():
            print("⚠️ Los hooks detectaron problemas (esto es normal)")
            print("Los archivos han sido modificados automáticamente")
        else:
            print("✅ Commit exitoso")
        
        print(f"\n🎯 RESULTADO:")
        print(f"✅ Pre-commit configurado y funcionando")
        print(f"📁 Proyecto creado en: {proyecto_demo.absolute()}")
        
        # Volver al directorio original
        os.chdir(self.proyecto_actual)
        
        if '1' not in self.ejercicios_completados:
            self.ejercicios_completados.append('1')
    
    def ejercicio_2_black_formateo(self):
        """Ejercicio 2: Configurar Black para formateo automático"""
        print("\n🎯 EJERCICIO 2: CONFIGURAR BLACK (FORMATEO)")
        print("="*55)
        
        # Verificar instalación de Black
        if not self._verificar_comando("black"):
            print("📦 Instalando Black...")
            if not self._ejecutar_comando("pip install black"):
                print("❌ Error instalando Black")
                return
        
        print("✅ Black disponible")
        
        # Crear archivo de ejemplo con formato malo
        print("\n📋 Creando archivo con formato inconsistente...")
        
        codigo_mal_formateado = '''# Archivo con formato inconsistente
import os,sys
from pathlib import Path

def funcion_mal_formateada( x , y ):
    if x>0:
        resultado=x*y+1
        return resultado
    else:return 0

class MiClase:
    def __init__(self,valor):
        self.valor=valor
        
    def metodo_largo(self,parametro_uno,parametro_dos,parametro_tres,parametro_cuatro):
        return parametro_uno+parametro_dos+parametro_tres+parametro_cuatro

# Lista mal formateada
mi_lista=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]

# Diccionario mal formateado  
mi_dict={"clave_uno":1,"clave_dos":2,"clave_tres":3}
'''
        
        with open("codigo_malo.py", "w") as f:
            f.write(codigo_mal_formateado)
        
        print("📄 Archivo codigo_malo.py creado")
        
        # Mostrar el código antes de formatear
        print(f"\n📋 Código ANTES del formateo:")
        print("-" * 50)
        with open("codigo_malo.py", "r") as f:
            print(f.read()[:300] + "...")
        
        # Aplicar Black
        print(f"\n🔧 Aplicando Black...")
        
        resultado = self._ejecutar_comando_con_output("black codigo_malo.py")
        print(f"✅ {resultado}")
        
        # Mostrar el código después de formatear
        print(f"\n📋 Código DESPUÉS del formateo:")
        print("-" * 50)
        with open("codigo_malo.py", "r") as f:
            contenido_formateado = f.read()
            print(contenido_formateado[:400] + "...")
        
        # Crear configuración de Black en pyproject.toml
        print(f"\n📋 Creando configuración personalizada...")
        
        config_black = '''[tool.black]
line-length = 88
target-version = ['py39']
include = '\\.pyi?$'
extend-exclude = """
/(
  # directories
  \\.eggs
  | \\.git
  | \\.hg
  | \\.mypy_cache
  | \\.pytest_cache
  | \\.venv
  | build
  | dist
)/
"""
'''
        
        with open("pyproject.toml", "w") as f:
            f.write(config_black)
        
        print("✅ Configuración de Black guardada en pyproject.toml")
        
        # Agregar Black a pre-commit
        print(f"\n📋 Agregando Black a pre-commit...")
        
        config_precommit = {
            'repos': [
                {
                    'repo': 'https://github.com/pre-commit/pre-commit-hooks',
                    'rev': 'v4.4.0',
                    'hooks': [
                        {'id': 'trailing-whitespace'},
                        {'id': 'end-of-file-fixer'},
                    ]
                },
                {
                    'repo': 'https://github.com/psf/black',
                    'rev': '23.1.0',
                    'hooks': [
                        {
                            'id': 'black',
                            'language_version': 'python3'
                        }
                    ]
                }
            ]
        }
        
        with open(".pre-commit-config.yaml", "w") as f:
            yaml.dump(config_precommit, f, default_flow_style=False)
        
        print("✅ Black agregado a pre-commit")
        
        # Probar configuración
        print(f"\n🧪 Probando configuración...")
        
        # Crear otro archivo con errores de formato
        codigo_test = '''def test_function(a,b,c):
    return a+b+c
'''
        
        with open("test_format.py", "w") as f:
            f.write(codigo_test)
        
        # Ejecutar pre-commit en el archivo
        resultado = self._ejecutar_comando_con_output("pre-commit run black --files test_format.py")
        print(f"📊 Resultado: {resultado}")
        
        # Mostrar archivo corregido
        with open("test_format.py", "r") as f:
            print(f"\n📄 Archivo corregido:")
            print(f.read())
        
        print(f"\n🎯 EJERCICIO COMPLETADO:")
        print(f"✅ Black configurado y funcionando")
        print(f"✅ Formateo automático activo")
        print(f"✅ Integración con pre-commit")
        
        if '2' not in self.ejercicios_completados:
            self.ejercicios_completados.append('2')
    
    def ejercicio_3_flake8_linting(self):
        """Ejercicio 3: Configurar Flake8 para linting"""
        print("\n🎯 EJERCICIO 3: CONFIGURAR FLAKE8 (LINTING)")
        print("="*55)
        
        # Verificar instalación
        if not self._verificar_comando("flake8"):
            print("📦 Instalando Flake8...")
            if not self._ejecutar_comando("pip install flake8"):
                print("❌ Error instalando Flake8")
                return
        
        print("✅ Flake8 disponible")
        
        # Crear archivo con errores de estilo
        print("\n📋 Creando archivo con errores de estilo...")
        
        codigo_con_errores = '''import os, sys  # E401: multiple imports on one line
import json
import requests  # not used - F401

def funcion_problemas( x,y ):  # E201, E202: whitespace issues
    # E302: expected 2 blank lines
    z=x+y  # E225: missing whitespace around operator
    if z>10:  # E225: missing whitespace
        print("Mayor a 10")  # Fine
        resultado= z*2  # E225: missing whitespace
    else:
        resultado=0  # E225: missing whitespace
    
    return resultado

# E303: too many blank lines




class MiClase:  # E302: expected 2 blank lines
    def __init__(self, valor):
        self.valor = valor
        unused_var = "no usado"  # F841: local variable not used
    
    def metodo_largo(self):  # E302: expected 2 blank lines
        # E501: line too long
        mi_string_muy_largo = "Esta es una línea extremadamente larga que viola la regla de 79 caracteres por línea de PEP 8"
        return mi_string_muy_largo

# W292: no newline at end of file'''
        
        with open("codigo_errores.py", "w") as f:
            f.write(codigo_con_errores)
        
        print("📄 Archivo codigo_errores.py creado con errores intencionales")
        
        # Ejecutar Flake8 para mostrar errores
        print(f"\n🔍 Analizando errores con Flake8...")
        resultado = self._ejecutar_comando_con_output("flake8 codigo_errores.py")
        
        if resultado:
            print(f"📊 Errores encontrados:")
            print("-" * 50)
            for linea in resultado.split('\n')[:10]:  # Mostrar primeros 10 errores
                if linea.strip():
                    print(f"  {linea}")
            if len(resultado.split('\n')) > 10:
                print(f"  ... y {len(resultado.split('\n')) - 10} errores más")
        else:
            print("🎯 No se encontraron errores")
        
        # Crear configuración personalizada de Flake8
        print(f"\n📋 Creando configuración personalizada...")
        
        config_flake8 = '''[flake8]
max-line-length = 88
exclude = 
    .git,
    __pycache__,
    build,
    dist,
    *.egg-info,
    .venv,
    .pytest_cache
ignore = 
    E203,  # whitespace before ':'
    W503,  # line break before binary operator  
    E501   # line too long (handled by black)
per-file-ignores =
    __init__.py:F401  # imported but unused
    tests/*:S101      # use of assert
max-complexity = 10
'''
        
        # Añadir a setup.cfg
        with open("setup.cfg", "w") as f:
            f.write(config_flake8)
        
        print("✅ Configuración guardada en setup.cfg")
        
        # Crear archivo corregido
        print(f"\n📋 Creando versión corregida del archivo...")
        
        codigo_corregido = '''import json
import os
import sys


def funcion_corregida(x, y):
    """Función con estilo correcto."""
    z = x + y
    if z > 10:
        print("Mayor a 10")
        resultado = z * 2
    else:
        resultado = 0
    
    return resultado


class MiClase:
    """Clase de ejemplo con estilo correcto."""
    
    def __init__(self, valor):
        self.valor = valor
    
    def metodo_corregido(self):
        """Método con línea de longitud apropiada."""
        mi_string = "Esta línea respeta el límite de 88 caracteres"
        return mi_string
'''
        
        with open("codigo_corregido.py", "w") as f:
            f.write(codigo_corregido)
        
        # Verificar archivo corregido
        print(f"🧪 Verificando archivo corregido...")
        resultado_corregido = self._ejecutar_comando_con_output("flake8 codigo_corregido.py")
        
        if resultado_corregido:
            print(f"⚠️ Aún hay algunos errores:")
            print(resultado_corregido)
        else:
            print("✅ ¡Archivo sin errores de Flake8!")
        
        # Agregar Flake8 a pre-commit
        print(f"\n📋 Agregando Flake8 a pre-commit...")
        
        config_precommit = {
            'repos': [
                {
                    'repo': 'https://github.com/pre-commit/pre-commit-hooks',
                    'rev': 'v4.4.0',
                    'hooks': [
                        {'id': 'trailing-whitespace'},
                        {'id': 'end-of-file-fixer'},
                    ]
                },
                {
                    'repo': 'https://github.com/psf/black',
                    'rev': '23.1.0',
                    'hooks': [{'id': 'black'}]
                },
                {
                    'repo': 'https://github.com/pycqa/flake8',
                    'rev': '6.0.0',
                    'hooks': [
                        {
                            'id': 'flake8',
                            'args': ['--max-line-length=88', '--extend-ignore=E203']
                        }
                    ]
                }
            ]
        }
        
        with open(".pre-commit-config.yaml", "w") as f:
            yaml.dump(config_precommit, f, default_flow_style=False)
        
        print("✅ Flake8 agregado a pre-commit")
        
        print(f"\n🎯 EJERCICIO COMPLETADO:")
        print(f"✅ Flake8 configurado para análisis de código")
        print(f"✅ Configuración personalizada creada")
        print(f"✅ Integración con pre-commit activa")
        print(f"📊 Errores comunes identificados y corregidos")
        
        if '3' not in self.ejercicios_completados:
            self.ejercicios_completados.append('3')
    
    def ejercicio_4_isort_imports(self):
        """Ejercicio 4: Configurar isort para organización de imports"""
        print("\n🎯 EJERCICIO 4: CONFIGURAR ISORT (IMPORTS)")
        print("="*52)
        
        # Verificar instalación
        if not self._verificar_comando("isort"):
            print("📦 Instalando isort...")
            if not self._ejecutar_comando("pip install isort"):
                print("❌ Error instalando isort")
                return
        
        print("✅ isort disponible")
        
        # Crear archivo con imports desordenados
        print("\n📋 Creando archivo con imports desordenados...")
        
        imports_desordenados = '''from pathlib import Path
import sys
import requests
from typing import Dict, List
import os
import json
from datetime import datetime
import yaml
from collections import defaultdict
import subprocess
from dataclasses import dataclass
import re
'''
        
        with open("imports_desordenados.py", "w") as f:
            f.write(imports_desordenados)
        
        print("📄 Archivo con imports desordenados creado")
        
        # Mostrar imports antes de organizar
        print(f"\n📋 Imports ANTES de organizar:")
        print("-" * 40)
        with open("imports_desordenados.py", "r") as f:
            print(f.read())
        
        # Aplicar isort
        print(f"\n🔧 Organizando imports con isort...")
        resultado = self._ejecutar_comando_con_output("isort imports_desordenados.py")
        print(f"✅ {resultado}")
        
        # Mostrar imports después de organizar
        print(f"\n📋 Imports DESPUÉS de organizar:")
        print("-" * 40)
        with open("imports_desordenados.py", "r") as f:
            print(f.read())
        
        # Crear configuración personalizada de isort
        print(f"\n📋 Creando configuración personalizada de isort...")
        
        config_isort = '''[tool.isort]
profile = "black"
multi_line_output = 3
line_length = 88
known_first_party = ["mi_proyecto"]
known_third_party = ["requests", "yaml", "pytest"]
sections = ["FUTURE", "STDLIB", "THIRDPARTY", "FIRSTPARTY", "LOCALFOLDER"]
skip_glob = ["**/migrations/*", "venv/*", ".venv/*"]
'''
        
        # Añadir a pyproject.toml
        try:
            with open("pyproject.toml", "r") as f:
                contenido_existente = f.read()
        except FileNotFoundError:
            contenido_existente = ""
        
        with open("pyproject.toml", "w") as f:
            f.write(contenido_existente + "\n" + config_isort)
        
        print("✅ Configuración guardada en pyproject.toml")
        
        # Crear ejemplo más complejo
        print(f"\n📋 Creando ejemplo complejo con diferentes tipos de imports...")
        
        ejemplo_complejo = '''# Imports mezclados de diferentes categorías
from mi_proyecto.models import Usuario
import os
from requests import Session
from datetime import datetime, timedelta
import sys
from pathlib import Path
from mi_proyecto.utils import helper_function
from typing import Dict, List, Optional
import json
from collections import defaultdict, Counter
import subprocess
from .local_module import LocalClass
'''
        
        with open("ejemplo_complejo.py", "w") as f:
            f.write(ejemplo_complejo)
        
        print("📄 Archivo complejo creado")
        
        # Organizar ejemplo complejo
        print(f"🔧 Organizando ejemplo complejo...")
        self._ejecutar_comando("isort ejemplo_complejo.py --diff")  # Mostrar diff
        self._ejecutar_comando("isort ejemplo_complejo.py")  # Aplicar cambios
        
        # Mostrar resultado
        print(f"\n📋 Resultado del ejemplo complejo:")
        print("-" * 40)
        with open("ejemplo_complejo.py", "r") as f:
            print(f.read())
        
        # Agregar isort a pre-commit
        print(f"\n📋 Agregando isort a pre-commit...")
        
        config_precommit = {
            'repos': [
                {
                    'repo': 'https://github.com/pre-commit/pre-commit-hooks',
                    'rev': 'v4.4.0',
                    'hooks': [
                        {'id': 'trailing-whitespace'},
                        {'id': 'end-of-file-fixer'},
                    ]
                },
                {
                    'repo': 'https://github.com/psf/black',
                    'rev': '23.1.0',
                    'hooks': [{'id': 'black'}]
                },
                {
                    'repo': 'https://github.com/pycqa/isort',
                    'rev': '5.12.0', 
                    'hooks': [
                        {
                            'id': 'isort',
                            'args': ['--profile', 'black']
                        }
                    ]
                },
                {
                    'repo': 'https://github.com/pycqa/flake8',
                    'rev': '6.0.0',
                    'hooks': [
                        {
                            'id': 'flake8',
                            'args': ['--max-line-length=88', '--extend-ignore=E203']
                        }
                    ]
                }
            ]
        }
        
        with open(".pre-commit-config.yaml", "w") as f:
            yaml.dump(config_precommit, f, default_flow_style=False)
        
        print("✅ isort agregado a pre-commit")
        
        # Probar integración completa
        print(f"\n🧪 Probando integración completa...")
        
        codigo_test_completo = '''from pathlib import Path
import sys
from typing import Dict
import requests

def test_function( x,y ):
    return x+y
'''
        
        with open("test_completo.py", "w") as f:
            f.write(codigo_test_completo)
        
        # Ejecutar pre-commit en el archivo
        resultado = self._ejecutar_comando_con_output("pre-commit run --files test_completo.py")
        
        print(f"📊 Resultado de pre-commit:")
        print("-" * 30)
        print(resultado)
        
        # Mostrar archivo final
        print(f"\n📄 Archivo final después de todos los hooks:")
        print("-" * 50)
        with open("test_completo.py", "r") as f:
            print(f.read())
        
        print(f"\n🎯 EJERCICIO COMPLETADO:")
        print(f"✅ isort configurado para organización automática")
        print(f"✅ Compatibilidad con Black configurada")
        print(f"✅ Integración completa con pre-commit")
        print(f"📊 Imports organizados por categorías")
        
        if '4' not in self.ejercicios_completados:
            self.ejercicios_completados.append('4')
    
    def verificar_configuracion(self):
        """Verifica que todas las herramientas estén configuradas correctamente"""
        print("\n🔍 VERIFICANDO CONFIGURACIÓN")
        print("="*40)
        
        # Verificar instalaciones
        herramientas = ["pre-commit", "black", "flake8", "isort"]
        
        print("📦 Verificando instalaciones:")
        for herramienta in herramientas:
            if self._verificar_comando(herramienta):
                print(f"  ✅ {herramienta}")
            else:
                print(f"  ❌ {herramienta} - No instalado")
        
        # Verificar archivos de configuración
        print(f"\n📄 Verificando archivos de configuración:")
        
        archivos_config = {
            ".pre-commit-config.yaml": "Configuración de pre-commit",
            "pyproject.toml": "Configuración de herramientas Python",
            "setup.cfg": "Configuración alternativa"
        }
        
        for archivo, descripcion in archivos_config.items():
            if Path(archivo).exists():
                print(f"  ✅ {archivo} - {descripcion}")
            else:
                print(f"  ⚠️ {archivo} - No encontrado")
        
        # Verificar hooks instalados
        print(f"\n🔗 Verificando hooks de pre-commit:")
        
        if Path(".git").exists():
            resultado = self._ejecutar_comando_con_output("pre-commit --version", silent=True)
            if resultado:
                print(f"  ✅ Pre-commit funcional: {resultado.strip()}")
                
                # Verificar hooks específicos
                try:
                    resultado_hooks = self._ejecutar_comando_con_output("pre-commit run --all-files --dry-run")
                    if "passed" in resultado_hooks or "Passed" in resultado_hooks:
                        print(f"  ✅ Hooks configurados y funcionales")
                    else:
                        print(f"  ⚠️ Hooks pueden tener problemas")
                except:
                    print(f"  ⚠️ No se pudieron verificar los hooks")
            else:
                print(f"  ❌ Pre-commit no funcional")
        else:
            print(f"  ⚠️ No es un repositorio Git")
        
        print(f"\n📊 RESUMEN DE VERIFICACIÓN:")
        print(f"-" * 30)
        
        # Contar ejercicios completados
        completados = len(self.ejercicios_completados)
        total = 8  # Número total de ejercicios principales
        
        print(f"🎯 Ejercicios completados: {completados}/{total}")
        print(f"📈 Progreso: {(completados/total*100):.0f}%")
        
        if completados >= 4:
            print(f"✅ ¡Configuración básica completa!")
        elif completados >= 2:
            print(f"🔄 Configuración en progreso")
        else:
            print(f"🚀 ¡Comienza con el ejercicio 1!")
    
    def generar_reporte_calidad(self):
        """Genera un reporte de calidad de código"""
        print("\n📊 GENERANDO REPORTE DE CALIDAD")
        print("="*45)
        
        if not Path(".git").exists():
            print("⚠️ Necesitas un repositorio Git para generar el reporte")
            return
        
        reporte = {
            'timestamp': os.popen('date').read().strip(),
            'herramientas': {},
            'archivos_analizados': 0,
            'errores_encontrados': 0,
            'recomendaciones': []
        }
        
        # Buscar archivos Python
        archivos_py = list(Path(".").glob("**/*.py"))
        reporte['archivos_analizados'] = len(archivos_py)
        
        print(f"📄 Archivos Python encontrados: {len(archivos_py)}")
        
        # Ejecutar Flake8 si está disponible
        if self._verificar_comando("flake8"):
            print("\n🔍 Ejecutando análisis con Flake8...")
            resultado_flake8 = self._ejecutar_comando_con_output("flake8 . --count")
            
            try:
                errores_flake8 = int(resultado_flake8.split('\n')[-2]) if resultado_flake8 else 0
            except:
                errores_flake8 = 0
                
            reporte['herramientas']['flake8'] = {
                'errores': errores_flake8,
                'status': 'bien' if errores_flake8 == 0 else 'necesita_atencion'
            }
            
            print(f"  📊 Errores de Flake8: {errores_flake8}")
        
        # Verificar format con Black
        if self._verificar_comando("black"):
            print("\n🎨 Verificando formateo con Black...")
            resultado_black = self._ejecutar_comando_con_output("black . --check --diff")
            
            necesita_formato = "would reformat" in resultado_black
            
            reporte['herramientas']['black'] = {
                'necesita_formato': necesita_formato,
                'status': 'bien' if not necesita_formato else 'necesita_formato'
            }
            
            if necesita_formato:
                print(f"  ⚠️ Algunos archivos necesitan formateo")
            else:
                print(f"  ✅ Código bien formateado")
        
        # Verificar imports con isort
        if self._verificar_comando("isort"):
            print("\n📋 Verificando imports con isort...")
            resultado_isort = self._ejecutar_comando_con_output("isort . --check-only --diff")
            
            necesita_sort = "Fixing" in resultado_isort
            
            reporte['herramientas']['isort'] = {
                'necesita_sort': necesita_sort,
                'status': 'bien' if not necesita_sort else 'necesita_ordenamiento'
            }
            
            if necesita_sort:
                print(f"  ⚠️ Algunos imports necesitan ordenamiento")
            else:
                print(f"  ✅ Imports bien organizados")
        
        # Generar recomendaciones
        if reporte['herramientas'].get('flake8', {}).get('errores', 0) > 0:
            reporte['recomendaciones'].append("Corregir errores de Flake8")
        
        if reporte['herramientas'].get('black', {}).get('necesita_formato', False):
            reporte['recomendaciones'].append("Ejecutar Black para formatear código")
            
        if reporte['herramientas'].get('isort', {}).get('necesita_sort', False):
            reporte['recomendaciones'].append("Ejecutar isort para organizar imports")
        
        # Mostrar reporte
        print(f"\n📊 REPORTE DE CALIDAD - {reporte['timestamp']}")
        print("="*60)
        print(f"📄 Archivos analizados: {reporte['archivos_analizados']}")
        
        for herramienta, datos in reporte['herramientas'].items():
            status_emoji = "✅" if datos['status'] == 'bien' else "⚠️"
            print(f"{status_emoji} {herramienta.upper()}: {datos['status']}")
        
        if reporte['recomendaciones']:
            print(f"\n🎯 RECOMENDACIONES:")
            for i, rec in enumerate(reporte['recomendaciones'], 1):
                print(f"  {i}. {rec}")
        else:
            print(f"\n🎉 ¡CÓDIGO EN EXCELENTE ESTADO!")
        
        # Guardar reporte
        with open("calidad_reporte.json", "w") as f:
            json.dump(reporte, f, indent=2)
        
        print(f"\n💾 Reporte guardado en: calidad_reporte.json")
    
    def mostrar_completados(self):
        """Muestra ejercicios completados"""
        print(f"\n📋 EJERCICIOS COMPLETADOS")
        print("="*35)
        
        if not self.ejercicios_completados:
            print("⚠️ No hay ejercicios completados aún")
            return
        
        ejercicios_nombres = {
            '1': "Pre-commit Básico",
            '2': "Black (Formateo)",
            '3': "Flake8 (Linting)",
            '4': "isort (Imports)",
            '5': "MyPy (Type Checking)",
            '6': "Bandit (Security)",
            '7': "Configuración Completa",
            '8': "Integración CI/CD"
        }
        
        for num in sorted(self.ejercicios_completados):
            nombre = ejercicios_nombres.get(num, f"Ejercicio {num}")
            print(f"  ✅ {num}. {nombre}")
        
        completados = len(self.ejercicios_completados)
        total = len(ejercicios_nombres)
        progreso = (completados / total) * 100
        
        print(f"\n📊 Progreso total: {completados}/{total} ({progreso:.0f}%)")
        
        if progreso == 100:
            print("🎉 ¡TODOS LOS EJERCICIOS COMPLETADOS!")
        elif progreso >= 75:
            print("🚀 ¡Excelente progreso! Casi terminado")
        elif progreso >= 50:
            print("👍 ¡Buen avance! Sigue así")
        else:
            print("💪 ¡Sigue practicando!")
    
    # Métodos auxiliares
    def _verificar_comando(self, comando: str) -> bool:
        """Verifica si un comando está disponible"""
        try:
            subprocess.run([comando, "--version"], capture_output=True, check=True)
            return True
        except (subprocess.CalledProcessError, FileNotFoundError):
            return False
    
    def _ejecutar_comando(self, comando: str) -> bool:
        """Ejecuta un comando y retorna True si fue exitoso"""
        try:
            resultado = subprocess.run(comando.split(), capture_output=True, text=True)
            return resultado.returncode == 0
        except Exception:
            return False
    
    def _ejecutar_comando_con_output(self, comando: str, silent: bool = False) -> str:
        """Ejecuta un comando y retorna su output"""
        try:
            resultado = subprocess.run(comando.split(), capture_output=True, text=True)
            output = resultado.stdout + resultado.stderr
            return output.strip()
        except Exception as e:
            if not silent:
                return f"Error: {e}"
            return ""

def main():
    """Función principal"""
    print("🔧 ¡Bienvenido a los Ejercicios de Pre-commit y Linting!")
    
    ejercicios = EjerciciosPreCommit()
    
    while True:
        ejercicios.mostrar_menu()
        
        try:
            opcion = input("\n🎯 Selecciona una opción (0-12): ").strip()
            
            if opcion == '0':
                print("\n🎓 ¡Gracias por practicar Pre-commit y Linting!")
                print("🚀 ¡Sigue manteniendo la calidad de tu código!")
                break
            
            ejercicios.ejecutar_ejercicio(opcion)
            
        except KeyboardInterrupt:
            print("\n\n⚠️ Programa interrumpido")
            break
        except Exception as e:
            print(f"❌ Error inesperado: {e}")
        
        # Pausa para leer resultados
        if opcion != '0':
            input("\n📥 Presiona Enter para continuar...")

if __name__ == "__main__":
    main()