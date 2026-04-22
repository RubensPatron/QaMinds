#!/usr/bin/env python3
"""
Script de Setup Inicial
=======================

Este script automatiza la configuración inicial del proyecto de aprendizaje Python completo.
Ayuda a verificar dependencias, crear ambientes virtuales, e instalar herramientas necesarias.

Uso: python setup_inicial.py
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

class SetupInicial:
    def __init__(self):
        self.sistema = platform.system()
        self.python_version = sys.version_info
        self.proyecto_root = Path(__file__).parent
        
    def mostrar_bienvenida(self):
        """Mensaje de bienvenida"""
        print("🐍" + "="*60)
        print("   SETUP INICIAL - PROYECTO APRENDIZAJE PYTHON COMPLETO")
        print("="*64)
        print(f"📍 Ubicación: {self.proyecto_root}")
        print(f"💻 Sistema: {self.sistema}")
        print(f"🐍 Python: {self.python_version.major}.{self.python_version.minor}.{self.python_version.micro}")
        print("="*64)
    
    def verificar_python(self):
        """Verificar versión de Python"""
        print("\n🔍 Verificando Python...")
        
        if self.python_version.major < 3 or (self.python_version.major == 3 and self.python_version.minor < 9):
            print("❌ ERROR: Se requiere Python 3.9 o superior")
            print("   Descarga desde: https://python.org/downloads/")
            return False
        
        print(f"✅ Python {self.python_version.major}.{self.python_version.minor} OK")
        return True
    
    def verificar_pip(self):
        """Verificar instalación de pip"""
        print("\n🔍 Verificando pip...")
        
        try:
            import pip
            result = subprocess.run([sys.executable, "-m", "pip", "--version"], 
                                  capture_output=True, text=True)
            if result.returncode == 0:
                print("✅ pip disponible")
                return True
        except ImportError:
            pass
        
        print("❌ pip no encontrado")
        return False
    
    def verificar_git(self):
        """Verificar instalación de Git"""
        print("\n🔍 Verificando Git...")
        
        try:
            result = subprocess.run(["git", "--version"], capture_output=True, text=True)
            if result.returncode == 0:
                print("✅ Git instalado")
                return True
        except FileNotFoundError:
            pass
        
        print("❌ Git no encontrado")
        print("   Descarga desde: https://git-scm.com/downloads")
        return False
    
    def crear_ambiente_virtual(self):
        """Crear ambiente virtual principal"""
        print("\n📦 Creando ambiente virtual...")
        
        venv_path = self.proyecto_root / "venv"
        
        if venv_path.exists():
            print("✅ Ambiente virtual ya existe")
            return True
        
        try:
            subprocess.run([sys.executable, "-m", "venv", str(venv_path)], 
                         check=True, capture_output=True)
            print("✅ Ambiente virtual creado en: venv/")
            self.mostrar_activacion_venv()
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ Error creando ambiente virtual: {e}")
            return False
    
    def mostrar_activacion_venv(self):
        """Mostrar comandos para activar ambiente virtual"""
        print("\n💡 Para activar el ambiente virtual:")
        if self.sistema == "Windows":
            print("   venv\\Scripts\\activate")
        else:
            print("   source venv/bin/activate")
        
        print("\n💡 Para desactivar:")
        print("   deactivate")
    
    def instalar_dependencias_basicas(self):
        """Instalar dependencias básicas"""
        print("\n📥 Opciones de instalación:")
        print("   1. Dependencias básicas (rápido)")
        print("   2. Todas las dependencias del curso (completo)")
        print("   3. Saltar instalación")
        
        opcion = input("\n¿Qué opción prefieres? (1/2/3): ").strip()
        
        if opcion == '3':
            print("⏭️  Saltando instalación de dependencias")
            return True
        elif opcion not in ['1', '2']:
            print("⏭️  Opción no válida, saltando instalación")
            return True
        
        # Determinar ejecutable de pip en el venv
        venv_path = self.proyecto_root / "venv"
        if self.sistema == "Windows":
            pip_exe = venv_path / "Scripts" / "pip"
        else:
            pip_exe = venv_path / "bin" / "pip"
        
        if not pip_exe.exists():        
            print("❌ Ambiente virtual no encontrado. Crear primero.")
            return False
        
        if opcion == '1':
            # Dependencias esenciales para empezar
            dependencias_basicas = [
                "pytest>=7.0.0",
                "behave>=1.2.6", 
                "black>=22.0.0",
                "flake8>=5.0.0",
                "pre-commit>=2.20.0"
            ]
            
            print("📦 Instalando dependencias básicas...")
            try:
                for dep in dependencias_basicas:
                    print(f"   Instalando {dep}...")
                    subprocess.run([str(pip_exe), "install", dep], 
                                 check=True, capture_output=True)
                
                print("✅ Dependencias básicas instaladas")
                return True
                
            except subprocess.CalledProcessError as e:
                print(f"❌ Error instalando dependencias: {e}")
                return False
        
        elif opcion == '2':
            # Instalar desde requirements-master.txt
            requirements_file = self.proyecto_root / "requirements-master.txt"
            
            if not requirements_file.exists():
                print("❌ Archivo requirements-master.txt no encontrado")
                return False
            
            print("📦 Instalando TODAS las dependencias del curso...")
            print("⏱️  Esto puede tomar varios minutos...")
            
            try:
                subprocess.run([str(pip_exe), "install", "-r", str(requirements_file)], 
                             check=True, capture_output=True)
                
                print("✅ Todas las dependencias instaladas exitosamente")
                print("🎉 ¡Listo para cualquier módulo del curso!")
                return True
                
            except subprocess.CalledProcessError as e:
                print(f"❌ Error instalando desde requirements-master.txt: {e}")
                print("💡 Puedes instalar manualmente con:")
                print(f"   pip install -r {requirements_file}")
                return False
    
    def configurar_git(self):
        """Configurar Git básico"""
        print("\n🌿 ¿Configurar Git? (y/n): ", end="")
        respuesta = input().lower().strip()
        
        if respuesta != 'y':
            print("⏭️  Saltando configuración de Git")
            return True
        
        # Verificar si ya está configurado
        try:
            result = subprocess.run(["git", "config", "--global", "user.name"], 
                                  capture_output=True, text=True)
            if result.returncode == 0 and result.stdout.strip():
                print("✅ Git ya está configurado")
                return True
        except FileNotFoundError:
            print("❌ Git no disponible")
            return False
        
        # Configurar usuario
        print("📝 Configuración de Git:")
        nombre = input("   Nombre completo: ").strip()
        email = input("   Email: ").strip()
        
        if nombre and email:
            try:
                subprocess.run(["git", "config", "--global", "user.name", nombre], check=True)
                subprocess.run(["git", "config", "--global", "user.email", email], check=True)
                print("✅ Git configurado correctamente")
                return True
            except subprocess.CalledProcessError:
                print("❌ Error configurando Git")
                return False
        else:
            print("⏭️  Configuración de Git omitida")
            return True
    
    def crear_estructura_inicial(self):
        """Crear archivos y carpetas adicionales útiles"""
        print("\n📁 Creando estructura de trabajo...")
        
        # Crear carpetas de trabajo
        carpetas_trabajo = [
            "playground",  # Para experimentar
            "notes",       # Para notas personales
            "resources"    # Para recursos adicionales
        ]
        
        for carpeta in carpetas_trabajo:
            carpeta_path = self.proyecto_root / carpeta
            carpeta_path.mkdir(exist_ok=True)
        
        # Crear archivo de notas inicial
        notas_path = self.proyecto_root / "notes" / "mi_progreso.md"
        if not notas_path.exists():
            contenido_notas = f"""# Mi Progreso en Python

## Fecha de Inicio: {self.obtener_fecha_actual()}

### Módulos Completados:
- [ ] 01-python-basico
- [ ] 02-ambientes-virtuales
- [ ] 03-pip-y-paquetes
- [ ] 04-behave-bdd
- [ ] 05-git-basico
- [ ] 06-gitlab-ci-cd
- [ ] 07-appium-mobile-testing
- [ ] 08-android-studio-setup

### Notas Personales:
(Agrega aquí tus notas y aprendizajes)

### Próximos Pasos:
1. Completar setup inicial
2. Comenzar con Python básico
3. ...

"""
            notas_path.write_text(contenido_notas, encoding='utf-8')
        
        print("✅ Estructura de trabajo creada")
        return True
    
    def obtener_fecha_actual(self):
        """Obtener fecha actual formateada"""
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d")
    
    def mostrar_proximos_pasos(self):
        """Mostrar qué hacer después del setup"""
        print("\n🎯 PRÓXIMOS PASOS:")
        print("="*50)
        print("1. 📖 Lee el README.md principal del proyecto")
        print("2. 🌿 Activa tu ambiente virtual")
        print("3. 📚 Comienza con el módulo 01-python-basico")
        print("4. 📝 Usa notes/mi_progreso.md para seguimiento")
        print("5. 🎮 Usa playground/ para experimentar")
        print()
        print("💡 COMANDOS ÚTILES:")
        if self.sistema == "Windows":
            print("   Activar venv: venv\\Scripts\\activate")
        else:
            print("   Activar venv: source venv/bin/activate")
        print("   Instalar deps: pip install -r requirements-master.txt")
        print("   Ver progreso: code notes/mi_progreso.md")
        print()
        print("🚀 ¡Listo para comenzar tu viaje Python!")
    
    def run(self):
        """Ejecutar setup completo"""
        self.mostrar_bienvenida()
        
        # Verificaciones
        checks = [
            self.verificar_python(),
            self.verificar_pip(), 
            self.verificar_git()
        ]
        
        if not all(checks):
            print("\n❌ Setup no puede continuar. Resolver errores anteriores.")
            return False
        
        # Configuración
        setup_steps = [
            self.crear_ambiente_virtual(),
            self.instalar_dependencias_basicas(),
            self.configurar_git(), 
            self.crear_estructura_inicial()
        ]
        
        if all(setup_steps):
            print("\n✅ SETUP COMPLETADO EXITOSAMENTE! 🎉")
            self.mostrar_proximos_pasos()
        else:
            print("\n⚠️  Setup completado con algunos errores.")
            print("   Revisa los mensajes anteriores.")

def main():
    """Función principal"""
    try:
        setup = SetupInicial()
        setup.run()
    except KeyboardInterrupt:
        print("\n\n⏹️  Setup cancelado por el usuario.")
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")
        print("   Por favor reporta este error.")

if __name__ == "__main__":
    main()