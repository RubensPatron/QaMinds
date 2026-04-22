#!/usr/bin/env python3
"""
Script de Práctica: Gestión de Ambientes Virtuales
==================================================

Este script te guía a través de la creación y gestión de ambientes virtuales.

Uso: python ambientes_practica.py
"""

import os
import subprocess
import sys
import platform
from pathlib import Path

class GestorAmbientes:
    """Clase para gestionar ambientes virtuales de forma educativa"""
    
    def __init__(self):
        self.sistema = platform.system()
        self.es_windows = self.sistema == "Windows"
        
    def mostrar_info_python(self):
        """Muestra información actual de Python"""
        print("🐍 Información de Python actual:")
        print(f"Versión: {sys.version}")
        print(f"Ejecutable: {sys.executable}")
        print(f"Path: {sys.path[:3]}...")  # Primeros 3 paths
        
    def verificar_venv(self):
        """Verifica si venv está disponible"""
        try:
            import venv
            print("✅ venv está disponible")
            return True
        except ImportError:
            print("❌ venv no está disponible")
            return False
    
    def crear_ambiente_venv(self, nombre_ambiente):
        """Crea un ambiente virtual con venv"""
        print(f"\n📦 Creando ambiente '{nombre_ambiente}' con venv...")
        
        try:
            # Crear el ambiente
            cmd = [sys.executable, "-m", "venv", nombre_ambiente]
            resultado = subprocess.run(cmd, capture_output=True, text=True)
            
            if resultado.returncode == 0:
                print(f"✅ Ambiente '{nombre_ambiente}' creado exitosamente")
                self._mostrar_comandos_activacion(nombre_ambiente)
                return True
            else:
                print(f"❌ Error creando ambiente: {resultado.stderr}")
                return False
                
        except Exception as e:
            print(f"❌ Error: {e}")
            return False
    
    def _mostrar_comandos_activacion(self, nombre_ambiente):
        """Muestra cómo activar el ambiente según el SO"""
        print(f"\n💡 Para activar el ambiente '{nombre_ambiente}':")
        
        if self.es_windows:
            print(f"   {nombre_ambiente}\\Scripts\\activate")
        else:
            print(f"   source {nombre_ambiente}/bin/activate")
        
        print("\n💡 Para desactivar:")
        print("   deactivate")
    
    def listar_paquetes_ejemplo(self):
        """Lista paquetes del ambiente actual"""
        print("\n📋 Paquetes instalados en el ambiente actual:")
        try:
            resultado = subprocess.run([sys.executable, "-m", "pip", "list"], 
                                     capture_output=True, text=True)
            print(resultado.stdout)
        except Exception as e:
            print(f"❌ Error listando paquetes: {e}")
    
    def crear_requirements_ejemplo(self):
        """Crea un archivo requirements.txt de ejemplo"""
        contenido_requirements = """# Ejemplo de requirements.txt
# Web framework
flask==2.3.2
requests==2.31.0

# Testing
pytest==7.4.0
pytest-cov==4.1.0

# Desarrollo
black==23.7.0
flake8==6.0.0

# Opcional: Especificar versión mínima
numpy>=1.20.0

# Opcional: Versión flexible
matplotlib~=3.5.0
"""
        
        try:
            with open("requirements_ejemplo.txt", "w") as f:
                f.write(contenido_requirements)
            print("✅ Archivo 'requirements_ejemplo.txt' creado")
            print("\n💡 Para instalar estas dependencias:")
            print("   pip install -r requirements_ejemplo.txt")
        except Exception as e:
            print(f"❌ Error creando requirements: {e}")
    
    def mostrar_buenas_practicas(self):
        """Muestra las buenas prácticas"""
        print("\n🏆 BUENAS PRÁCTICAS:")
        print("1. ✅ Un ambiente virtual por proyecto")
        print("2. ✅ Nombrar ambientes de forma descriptiva")
        print("3. ✅ Incluir requirements.txt en el proyecto")
        print("4. ✅ Agregar venv/ a .gitignore")
        print("5. ✅ Documentar versión Python requerida")
        print("6. ❌ NO instalar paquetes globalmente para proyectos")
        print("7. ❌ NO subir la carpeta venv/ a control versiones")

def menu_principal():
    """Menú principal interactivo"""
    gestor = GestorAmbientes()
    
    while True:
        print("\n" + "="*50)
        print("🔧 PRÁCTICA DE AMBIENTES VIRTUALES")
        print("="*50)
        print("1. Mostrar información de Python actual")
        print("2. Verificar disponibilidad de venv")
        print("3. Crear nuevo ambiente virtual")
        print("4. Listar paquetes del ambiente actual")
        print("5. Crear requirements.txt de ejemplo")
        print("6. Mostrar buenas prácticas")
        print("7. Salir")
        
        opcion = input("\nElige una opción (1-7): ")
        
        if opcion == "1":
            gestor.mostrar_info_python()
        elif opcion == "2":
            gestor.verificar_venv()
        elif opcion == "3":
            nombre = input("Nombre del nuevo ambiente: ")
            if nombre:
                gestor.crear_ambiente_venv(nombre)
        elif opcion == "4":
            gestor.listar_paquetes_ejemplo()
        elif opcion == "5":
            gestor.crear_requirements_ejemplo()
        elif opcion == "6":
            gestor.mostrar_buenas_practicas()
        elif opcion == "7":
            print("¡Hasta luego! 👋")
            break
        else:
            print("❌ Opción no válida")
        
        input("\nPresiona Enter para continuar...")

# Ejercicios prácticos para el estudiante:
def ejercicios_sugeridos():
    """Lista de ejercicios para practicar"""
    print("""
🎯 EJERCICIOS ADICIONALES:

1. Crea tres ambientes diferentes:
   - proyecto-web (para Flask)
   - proyecto-datos (para pandas/numpy)
   - proyecto-test (para pytest)

2. En cada ambiente, instala diferentes paquetes y crea sus requirements.txt

3. Practica activar/desactivar ambientes y observar las diferencias en:
   - Ubicación de Python
   - Paquetes disponibles
   - Variables de entorno

4. Experimenta con diferentes herramientas:
   - Repite con conda si lo tienes instalado
   - Prueba pipenv o poetry si estás avanzado

5. Configura tu IDE favorito para usar el ambiente virtual
""")

if __name__ == "__main__":
    print("🚀 Iniciando práctica de ambientes virtuales...")
    
    # Mostrar ejercicios sugeridos al inicio
    ejercicios_sugeridos()
    
    # Ejecutar menú principal
    menu_principal()