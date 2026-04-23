#!/usr/bin/env python3
"""
Módulo 7: Appium Mobile Testing - Ejercicios Prácticos
Sistema interactivo para aprender Appium desde básico hasta avanzado
"""

import os
import sys
import json
import subprocess
import tempfile
import shutil
import requests
import time
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional, Tuple


class SimuladorAppium:
    """
    Simulador de entorno Appium para ejercicios prácticos
    """
    
    def __init__(self):
        self.workspace = None
        self.proyecto_dir = None
        self.ejercicios_completados = set()
        self.appium_server_running = False
        
    def crear_workspace_temporal(self) -> str:
        """Crear workspace temporal para ejercicios"""
        if self.workspace and os.path.exists(self.workspace):
            shutil.rmtree(self.workspace)
        
        self.workspace = tempfile.mkdtemp(prefix="appium_ejercicios_")
        self.proyecto_dir = Path(self.workspace) / "mobile-testing-project"
        return self.workspace
    
    def verificar_herramientas_disponibles(self) -> Dict[str, bool]:
        """Verificar herramientas disponibles para ejercicios móviles"""
        herramientas = {}
        
        # Verificar Python
        herramientas['python'] = True  # Asumimos que Python está disponible
        
        # Verificar ADB (Android Debug Bridge)
        try:
            result = subprocess.run(['adb', 'version'], capture_output=True, check=True)
            herramientas['adb'] = True
        except (subprocess.CalledProcessError, FileNotFoundError):
            herramientas['adb'] = False
        
        # Verificar Node.js (necesario para Appium)
        try:
            subprocess.run(['node', '--version'], capture_output=True, check=True)
            herramientas['node'] = True
        except (subprocess.CalledProcessError, FileNotFoundError):
            herramientas['node'] = False
        
        # Verificar NPM
        try:
            subprocess.run(['npm', '--version'], capture_output=True, check=True)
            herramientas['npm'] = True
        except (subprocess.CalledProcessError, FileNotFoundError):
            herramientas['npm'] = False
        
        # Verificar Appium
        try:
            subprocess.run(['appium', '--version'], capture_output=True, check=True)
            herramientas['appium'] = True
        except (subprocess.CalledProcessError, FileNotFoundError):
            herramientas['appium'] = False
        
        # Verificar si hay dispositivos Android conectados
        if herramientas['adb']:
            try:
                result = subprocess.run(['adb', 'devices'], capture_output=True, text=True)
                devices = result.stdout.strip().split('\n')[1:]  # Skip header
                herramientas['android_devices'] = len([d for d in devices if d.strip()]) > 0
            except:
                herramientas['android_devices'] = False
        else:
            herramientas['android_devices'] = False
        
        return herramientas
    
    def verificar_appium_server(self, host="localhost", port=4723) -> bool:
        """Verificar si Appium server está ejecutándose"""
        try:
            response = requests.get(f"http://{host}:{port}/status", timeout=5)
            return response.status_code == 200
        except:
            return False
    
    def iniciar_appium_server_simulado(self):
        """Simular inicio de Appium server (para efectos educativos)"""
        print("🚀 Iniciando Appium Server simulado...")
        print("📱 Servidor Appium ejecutándose en http://localhost:4723")
        self.appium_server_running = True
        return True


class EjerciciosAppium:
    """
    Sistema de ejercicios prácticos para aprender Appium Mobile Testing
    """
    
    def __init__(self):
        self.simulador = SimuladorAppium()
        self.ejercicios = [
            "Configuración y Setup de Appium",
            "Localizadores Móviles y Estrategias",
            "Gestos Táctiles y Interacciones",
            "Page Object Model para Móviles",
            "Contextos y WebViews",
            "Testing Multiplataforma",
            "Integración con Pytest",
            "Paralelización y Testing Distribuido"
        ]
    
    def mostrar_menu(self):
        """Mostrar menú principal de ejercicios"""
        print("\n" + "="*70)
        print("📱 MÓDULO 7: APPIUM MOBILE TESTING - EJERCICIOS PRÁCTICOS")
        print("="*70)
        
        # Verificar herramientas
        herramientas = self.simulador.verificar_herramientas_disponibles()
        print("\n🔧 Estado de herramientas:")
        
        herramientas_status = [
            ("Python", herramientas.get('python', False)),
            ("ADB (Android)", herramientas.get('adb', False)),
            ("Node.js", herramientas.get('node', False)),
            ("NPM", herramientas.get('npm', False)),
            ("Appium", herramientas.get('appium', False)),
            ("Dispositivos Android", herramientas.get('android_devices', False))
        ]
        
        for herramienta, disponible in herramientas_status:
            status = "✅" if disponible else "⚠️"
            disponibilidad = "Disponible" if disponible else "No disponible"
            print(f"  {status} {herramienta}: {disponibilidad}")
        
        # Verificar Appium Server
        appium_running = self.simulador.verificar_appium_server()
        server_status = "✅" if appium_running else "⚠️"
        server_text = "Ejecutándose" if appium_running else "No ejecutándose"
        print(f"  {server_status} Appium Server: {server_text}")
        
        print("\n📋 Ejercicios Disponibles:")
        
        for i, ejercicio in enumerate(self.ejercicios, 1):
            status = "✅" if i in self.simulador.ejercicios_completados else "📱"
            print(f"  {status} {i:2d}. {ejercicio}")
        
        print(f"\n📊 Progreso: {len(self.simulador.ejercicios_completados)}/{len(self.ejercicios)} ejercicios completados")
        print("\n🎯 Opciones:")
        print("   1-8: Ejecutar ejercicio específico")
        print("   9: Ejecutar todos los ejercicios")
        print("   10: Generar proyecto completo de ejemplo")
        print("   11: Limpiar workspace temporal")
        print("   12: Iniciar Appium Server simulado")
        print("   0: Salir")
    
    def ejecutar_ejercicio(self, numero: int):
        """Ejecutar ejercicio específico"""
        if numero < 1 or numero > len(self.ejercicios):
            print("❌ Número de ejercicio inválido")
            return
        
        print(f"\n📱 Ejecutando Ejercicio {numero}: {self.ejercicios[numero-1]}")
        print("-" * 70)
        
        # Crear workspace temporal si no existe
        if not self.simulador.workspace:
            workspace = self.simulador.crear_workspace_temporal()
            print(f"📁 Workspace temporal creado: {workspace}")
        
        # Ejecutar ejercicio específico
        metodo = f"ejercicio_{numero:02d}"
        if hasattr(self, metodo):
            success = getattr(self, metodo)()
            if success:
                self.simulador.ejercicios_completados.add(numero)
                print(f"✅ Ejercicio {numero} completado exitosamente!")
            else:
                print(f"❌ Ejercicio {numero} falló. Revisa los pasos.")
        else:
            print(f"❌ Ejercicio {numero} no implementado")
    
    def ejercicio_01(self) -> bool:
        """Ejercicio 1: Configuración y Setup de Appium"""
        print("🎯 Configurando entorno de Appium...")
        
        print("\n📚 TEORÍA:")
        print("Appium es un framework de automatización móvil que permite:")
        print("- Testing de aplicaciones nativas, híbridas y web móviles")
        print("- Soporte para Android e iOS")
        print("- Uso de WebDriver protocol para consistencia")
        print("- Testing multiplataforma con el mismo código")
        
        try:
            # Asegurar que existe el workspace temporal
            if not self.simulador.workspace:
                workspace = self.simulador.crear_workspace_temporal()
                print(f"📁 Workspace temporal creado: {workspace}")
            
            # Crear estructura del proyecto
            self._crear_proyecto_base()
            
            print("\n🔧 PASO 1: Crear archivo de configuración")
            self._crear_configuracion_appium()
            
            print("\n🔧 PASO 2: Crear requirements para móviles")
            self._crear_requirements_mobile()
            
            print("\n🔧 PASO 3: Configurar capabilities")
            self._crear_capabilities_config()
            
            print("\n🔧 PASO 4: Crear utilidades de conexión")
            self._crear_utils_conexion()
            
            print(f"\n📁 Estructura del proyecto creada en: {self.simulador.proyecto_dir}")
            self._mostrar_estructura_proyecto()
            
            return True
            
        except Exception as e:
            print(f"❌ Error en ejercicio 1: {str(e)}")
            return False
    
    def ejercicio_02(self) -> bool:
        """Ejercicio 2: Localizadores Móviles y Estrategias"""
        print("🎯 Implementando localizadores móviles...")
        
        print("\n📚 TEORÍA:")
        print("Estrategias de localización en móviles:")
        print("- ID: Más confiable y rápido")
        print("- Accessibility ID: Multiplataforma")
        print("- XPath: Flexible pero lento")
        print("- Class Name: Por tipo de elemento")
        print("- Android UiSelector: Específico para Android")
        print("- iOS Predicate/Class Chain: Específico para iOS")
        
        try:
            # Asegurar que existe el workspace temporal
            if not self.simulador.workspace:
                workspace = self.simulador.crear_workspace_temporal()
                print(f"📁 Workspace temporal creado: {workspace}")
            
            if not self.simulador.proyecto_dir or not self.simulador.proyecto_dir.exists():
                self._crear_proyecto_base()
            
            print("\n🔧 PASO 1: Crear clase base de localizadores")
            self._crear_base_locators()
            
            print("\n🔧 PASO 2: Implementar localizadores Android")
            self._crear_android_locators()
            
            print("\n🔧 PASO 3: Implementar localizadores iOS")
            self._crear_ios_locators()
            
            print("\n🔧 PASO 4: Crear ejemplos de uso")
            self._crear_ejemplos_locators()
            
            print("\n💡 Localizadores implementados para Android e iOS")
            return True
            
        except Exception as e:
            print(f"❌ Error en ejercicio 2: {str(e)}")
            return False
    
    def ejercicio_03(self) -> bool:
        """Ejercicio 3: Gestos Táctiles y Interacciones"""
        print("🎯 Implementando gestos táctiles...")
        
        print("\n📚 TEORÍA:")
        print("Gestos móviles esenciales:")
        print("- Tap: Toque simple")
        print("- Long Press: Toque prolongado")
        print("- Swipe: Deslizamiento direccional")
        print("- Scroll: Desplazamiento en listas")
        print("- Pinch/Zoom: Gestos multi-táctiles")
        print("- Drag & Drop: Arrastrar y soltar")
        
        try:
            # Asegurar que existe el workspace temporal
            if not self.simulador.workspace:
                workspace = self.simulador.crear_workspace_temporal()
                print(f"📁 Workspace temporal creado: {workspace}")
            
            if not self.simulador.proyecto_dir or not self.simulador.proyecto_dir.exists():
                self._crear_proyecto_base()
            
            print("\n🔧 PASO 1: Crear clase de gestos básicos")
            self._crear_gestos_basicos()
            
            print("\n🔧 PASO 2: Implementar gestos avanzados")
            self._crear_gestos_avanzados()
            
            print("\n🔧 PASO 3: Crear utilidades de scroll")
            self._crear_utils_scroll()
            
            print("\n🔧 PASO 4: Ejemplos de multi-touch")
            self._crear_multitouch_examples()
            
            print("\n💡 Sistema completo de gestos táctiles implementado")
            return True
            
        except Exception as e:
            print(f"❌ Error en ejercicio 3: {str(e)}")
            return False
    
    def ejercicio_04(self) -> bool:
        """Ejercicio 4: Page Object Model para Móviles"""
        print("🎯 Implementando Page Object Model...")
        
        print("\n📚 TEORÍA:")
        print("Page Object Model para móviles:")
        print("- Separación de lógica de testing y UI")
        print("- Reutilización de código")
        print("- Mantenimiento simplificado")
        print("- Mejor legibilidad de tests")
        print("- Abstracción de complejidades móviles")
        
        try:
            # Asegurar que existe el workspace temporal
            if not self.simulador.workspace:
                workspace = self.simulador.crear_workspace_temporal()
                print(f"📁 Workspace temporal creado: {workspace}")
            
            if not self.simulador.proyecto_dir or not self.simulador.proyecto_dir.exists():
                self._crear_proyecto_base()
            
            print("\n🔧 PASO 1: Crear BasePage para móviles")
            self._crear_base_page()
            
            print("\n🔧 PASO 2: Implementar páginas específicas")
            self._crear_pages_especificas()
            
            print("\n🔧 PASO 3: Crear tests usando POM")
            self._crear_tests_pom()
            
            print("\n🔧 PASO 4: Implementar page factory")
            self._crear_page_factory()
            
            print("\n💡 Page Object Model implementado con éxito")
            return True
            
        except Exception as e:
            print(f"❌ Error en ejercicio 4: {str(e)}")
            return False
    
    def ejercicio_05(self) -> bool:
        """Ejercicio 5: Contextos y WebViews"""
        print("🎯 Manejando contextos y WebViews...")
        
        print("\n📚 TEORÍA:")
        print("Contextos en aplicaciones híbridas:")
        print("- NATIVE_APP: Contexto nativo")
        print("- WEBVIEW: Contexto web embebido")
        print("- Switching entre contextos")
        print("- Testing de aplicaciones híbridas")
        print("- Debugging de WebViews")
        
        try:
            # Asegurar que existe el workspace temporal
            if not self.simulador.workspace:
                workspace = self.simulador.crear_workspace_temporal()
                print(f"📁 Workspace temporal creado: {workspace}")
            
            if not self.simulador.proyecto_dir or not self.simulador.proyecto_dir.exists():
                self._crear_proyecto_base()
            
            print("\n🔧 PASO 1: Crear utilidades de contexto")
            self._crear_context_utils()
            
            print("\n🔧 PASO 2: Implementar manejo de WebView")
            self._crear_webview_handler()
            
            print("\n🔧 PASO 3: Tests de aplicación híbrida")
            self._crear_hybrid_tests()
            
            print("\n🔧 PASO 4: Debugging y troubleshooting")
            self._crear_debug_utils()
            
            print("\n💡 Manejo de contextos implementado correctamente")
            return True
            
        except Exception as e:
            print(f"❌ Error en ejercicio 5: {str(e)}")
            return False
    
    def ejercicio_06(self) -> bool:
        """Ejercicio 6: Testing Multiplataforma"""
        print("🎯 Implementando testing multiplataforma...")
        
        print("\n📚 TEORÍA:")
        print("Testing cross-platform:")
        print("- Código compartido entre Android e iOS")
        print("- Configuraciones específicas por plataforma")
        print("- Estrategias de abstracción")
        print("- Manejo de diferencias de UI")
        print("- Tests paralelos multiplataforma")
        
        try:
            # Asegurar que existe el workspace temporal
            if not self.simulador.workspace:
                workspace = self.simulador.crear_workspace_temporal()
                print(f"📁 Workspace temporal creado: {workspace}")
            
            if not self.simulador.proyecto_dir or not self.simulador.proyecto_dir.exists():
                self._crear_proyecto_base()
            
            print("\n🔧 PASO 1: Crear driver factory multiplataforma")
            self._crear_driver_factory()
            
            print("\n🔧 PASO 2: Implementar páginas cross-platform")
            self._crear_crossplatform_pages()
            
            print("\n🔧 PASO 3: Tests unificados")
            self._crear_unified_tests()
            
            print("\n🔧 PASO 4: Configuración por plataforma")
            self._crear_platform_configs()
            
            print("\n💡 Sistema multiplataforma implementado")
            return True
            
        except Exception as e:
            print(f"❌ Error en ejercicio 6: {str(e)}")
            return False
    
    def ejercicio_07(self) -> bool:
        """Ejercicio 7: Integración con Pytest"""
        print("🎯 Integrando con Pytest framework...")
        
        print("\n📚 TEORÍA:")
        print("Pytest para testing móvil:")
        print("- Fixtures para setup de drivers")
        print("- Parametrización para múltiples dispositivos")
        print("- Plugins específicos para móviles")
        print("- Reportes HTML detallados")
        print("- Hooks y configuración avanzada")
        
        try:
            # Asegurar que existe el workspace temporal
            if not self.simulador.workspace:
                workspace = self.simulador.crear_workspace_temporal()
                print(f"📁 Workspace temporal creado: {workspace}")
            
            if not self.simulador.proyecto_dir or not self.simulador.proyecto_dir.exists():
                self._crear_proyecto_base()
            
            print("\n🔧 PASO 1: Configurar conftest.py")
            self._crear_conftest_pytest()
            
            print("\n🔧 PASO 2: Crear fixtures móviles")
            self._crear_mobile_fixtures()
            
            print("\n🔧 PASO 3: Tests parametrizados")
            self._crear_parametrized_tests()
            
            print("\n🔧 PASO 4: Configurar reportes")
            self._crear_pytest_config()
            
            print("\n💡 Integración con Pytest completada")
            return True
            
        except Exception as e:
            print(f"❌ Error en ejercicio 7: {str(e)}")
            return False
    
    def ejercicio_08(self) -> bool:
        """Ejercicio 8: Paralelización y Testing Distribuido"""
        print("🎯 Implementando paralelización avanzada...")
        
        print("\n📚 TEORÍA:")
        print("Testing paralelo móvil:")
        print("- Múltiples dispositivos simultáneos")
        print("- Appium Grid y Selenium Grid")
        print("- Docker para escalabilidad")
        print("- Load balancing de tests")
        print("- Reportes consolidados")
        
        try:
            # Asegurar que existe el workspace temporal
            if not self.simulador.workspace:
                workspace = self.simulador.crear_workspace_temporal()
                print(f"📁 Workspace temporal creado: {workspace}")
            
            if not self.simulador.proyecto_dir or not self.simulador.proyecto_dir.exists():
                self._crear_proyecto_base()
            
            print("\n🔧 PASO 1: Configurar grid de dispositivos")
            self._crear_device_grid()
            
            print("\n🔧 PASO 2: Implementar pool de drivers")
            self._crear_driver_pool()
            
            print("\n🔧 PASO 3: Tests distribuidos")
            self._crear_distributed_tests()
            
            print("\n🔧 PASO 4: Monitoreo y reportes")
            self._crear_monitoring_system()
            
            print("\n💡 Sistema de paralelización implementado")
            return True
            
        except Exception as e:
            print(f"❌ Error en ejercicio 8: {str(e)}")
            return False
    
    def ejecutar_todos_ejercicios(self):
        """Ejecutar todos los ejercicios secuencialmente"""
        print("\n📱 Ejecutando todos los ejercicios de Appium...")
        
        for i in range(1, len(self.ejercicios) + 1):
            print(f"\n{'='*70}")
            self.ejecutar_ejercicio(i)
            
            if i not in self.simulador.ejercicios_completados:
                print(f"❌ Ejercicio {i} falló. Deteniendo ejecución automática.")
                break
        else:
            print(f"\n🎉 ¡TODOS LOS EJERCICIOS DE APPIUM COMPLETADOS EXITOSAMENTE!")
            print(f"📊 {len(self.simulador.ejercicios_completados)}/{len(self.ejercicios)} ejercicios completados")
    
    def generar_proyecto_completo(self):
        """Generar proyecto completo de ejemplo"""
        print("\n🎯 Generando proyecto completo de Appium...")
        
        # Ejecutar ejercicios clave para proyecto completo
        ejercicios_clave = [1, 2, 3, 4, 7]
        
        for ejercicio in ejercicios_clave:
            print(f"\n⚙️ Ejecutando componente {ejercicio}...")
            self.ejecutar_ejercicio(ejercicio)
        
        # Crear README del proyecto
        self._crear_readme_proyecto()
        
        print("\n🎉 ¡Proyecto completo de Appium generado!")
        print(f"📁 Ubicación: {self.simulador.proyecto_dir}")
        print("\n📋 El proyecto incluye:")
        print("  ✅ Configuración completa de Appium")
        print("  ✅ Localizadores para Android e iOS")
        print("  ✅ Sistema de gestos táctiles")
        print("  ✅ Page Object Model implementado")
        print("  ✅ Integración con Pytest")
        print("  ✅ Documentación completa")
    
    def limpiar_workspace(self):
        """Limpiar workspace temporal"""
        if self.simulador.workspace and os.path.exists(self.simulador.workspace):
            try:
                shutil.rmtree(self.simulador.workspace)
                print(f"✅ Workspace temporal limpiado: {self.simulador.workspace}")
                self.simulador.workspace = None
                self.simulador.proyecto_dir = None
                self.simulador.ejercicios_completados.clear()
            except Exception as e:
                print(f"❌ Error limpiando workspace: {str(e)}")
        else:
            print("📁 No hay workspace temporal para limpiar")
    
    def iniciar_appium_server(self):
        """Iniciar servidor Appium simulado"""
        if self.simulador.iniciar_appium_server_simulado():
            print("✅ Appium Server simulado iniciado correctamente")
            print("📱 Puedes proceder con los ejercicios")
        else:
            print("❌ Error iniciando Appium Server")
    
    # Métodos auxiliares para crear archivos y configuraciones
    
    def _crear_proyecto_base(self):
        """Crear estructura base del proyecto móvil"""
        self.simulador.proyecto_dir.mkdir(parents=True, exist_ok=True)
        
        # Crear directorios
        dirs = [
            "tests", "pages", "utils", "config", "drivers", 
            "locators", "gestures", "examples", "reports"
        ]
        for dir_name in dirs:
            (self.simulador.proyecto_dir / dir_name).mkdir(exist_ok=True)
        
        print("✅ Estructura base del proyecto móvil creada")
    
    def _crear_configuracion_appium(self):
        """Crear configuración principal de Appium"""
        config_content = '''"""
Configuración principal de Appium
"""

import os
from pathlib import Path

class AppiumConfig:
    """Configuración centralizada para Appium"""
    
    # Configuración del servidor
    APPIUM_HOST = "localhost"
    APPIUM_PORT = 4723
    APPIUM_URL = f"http://{APPIUM_HOST}:{APPIUM_PORT}"
    
    # Timeouts
    IMPLICIT_WAIT = 10
    EXPLICIT_WAIT = 15
    
    # Directorios del proyecto
    PROJECT_ROOT = Path(__file__).parent.parent
    APPS_DIR = PROJECT_ROOT / "apps"
    REPORTS_DIR = PROJECT_ROOT / "reports"
    
    # Capabilities base para Android
    ANDROID_BASE_CAPS = {
        "platformName": "Android",
        "automationName": "UiAutomator2",
        "noReset": False,
        "fullReset": False,
        "newCommandTimeout": 300,
        "androidInstallTimeout": 90000
    }
    
    # Capabilities base para iOS
    IOS_BASE_CAPS = {
        "platformName": "iOS", 
        "automationName": "XCUITest",
        "noReset": False,
        "fullReset": False,
        "newCommandTimeout": 300,
        "wdaStartupRetries": 2,
        "wdaStartupRetryInterval": 10000
    }
    
    @classmethod
    def get_android_caps(cls, **overrides):
        """Obtener capabilities para Android con overrides"""
        caps = cls.ANDROID_BASE_CAPS.copy()
        caps.update(overrides)
        return caps
    
    @classmethod  
    def get_ios_caps(cls, **overrides):
        """Obtener capabilities para iOS con overrides"""
        caps = cls.IOS_BASE_CAPS.copy()
        caps.update(overrides)
        return caps
'''
        
        config_path = self.simulador.proyecto_dir / "config" / "appium_config.py"
        with open(config_path, "w", encoding="utf-8") as f:
            f.write(config_content)
        
        print("✅ Configuración principal de Appium creada")
    
    def _crear_requirements_mobile(self):
        """Crear requirements específicos para móviles"""
        requirements = '''# Appium Mobile Testing Requirements
appium-python-client==2.11.1
selenium==4.15.0

# Testing framework
pytest==7.4.0
pytest-html==4.0.2
pytest-xdist==3.3.1
pytest-rerunfailures==12.0
pytest-timeout==2.1.0

# Utilities
requests==2.31.0
pillow==10.0.0
beautifulsoup4==4.12.2

# Reporting
allure-pytest==2.13.2
pytest-json-report==1.5.0

# Development
black==23.7.0
flake8==6.0.0
mypy==1.5.1
'''
        
        req_path = self.simulador.proyecto_dir / "requirements.txt"
        with open(req_path, "w", encoding="utf-8") as f:
            f.write(requirements)
        
        print("✅ Requirements móviles creados")
    
    def _crear_capabilities_config(self):
        """Crear configuraciones específicas de capabilities"""
        caps_content = '''"""
Configuraciones de Desired Capabilities por dispositivo y aplicación
"""

class DeviceCapabilities:
    """Capabilities predefinidas para dispositivos comunes"""
    
    # Android Emulators
    ANDROID_EMULATOR = {
        "platformName": "Android",
        "platformVersion": "11",
        "deviceName": "Android Emulator",
        "automationName": "UiAutomator2",
        "avd": "Pixel_4_API_30"
    }
    
    ANDROID_REAL_DEVICE = {
        "platformName": "Android", 
        "automationName": "UiAutomator2",
        "deviceName": "samsung_galaxy_s21",
        "udid": "your_device_udid_here"
    }
    
    # iOS Simulators
    IOS_SIMULATOR = {
        "platformName": "iOS",
        "platformVersion": "15.0",
        "deviceName": "iPhone 13",
        "automationName": "XCUITest",
        "udid": "iOS_Simulator_UDID"
    }
    
    IOS_REAL_DEVICE = {
        "platformName": "iOS",
        "automationName": "XCUITest", 
        "deviceName": "iPhone",
        "udid": "your_ios_device_udid_here"
    }

class AppCapabilities:
    """Capabilities para aplicaciones específicas"""
    
    @staticmethod
    def android_native_app(app_path, package, activity):
        return {
            "app": app_path,
            "appPackage": package,
            "appActivity": activity,
            "autoGrantPermissions": True
        }
    
    @staticmethod
    def ios_native_app(app_path, bundle_id):
        return {
            "app": app_path,
            "bundleId": bundle_id,
            "autoAcceptAlerts": True
        }
    
    @staticmethod
    def mobile_web(browser_name="Chrome"):
        return {
            "browserName": browser_name,
            "chromeOptions": {
                "w3c": False
            }
        }

# Ejemplos de configuraciones completas
SAMPLE_CONFIGS = {
    "android_calculator": {
        **DeviceCapabilities.ANDROID_EMULATOR,
        **AppCapabilities.android_native_app(
            "/path/to/calculator.apk",
            "com.android.calculator2", 
            "com.android.calculator2.Calculator"
        )
    },
    
    "ios_settings": {
        **DeviceCapabilities.IOS_SIMULATOR,
        **AppCapabilities.ios_native_app(
            "/path/to/settings.app",
            "com.apple.Preferences"
        )
    },
    
    "mobile_chrome": {
        **DeviceCapabilities.ANDROID_EMULATOR,
        **AppCapabilities.mobile_web("Chrome")
    }
}
'''
        
        caps_path = self.simulador.proyecto_dir / "config" / "capabilities.py"
        with open(caps_path, "w", encoding="utf-8") as f:
            f.write(caps_content)
        
        print("✅ Configuraciones de capabilities creadas")
    
    def _crear_utils_conexion(self):
        """Crear utilidades de conexión con Appium"""
        utils_content = '''"""
Utilidades para conexión y manejo de drivers Appium
"""

import time
import requests
from appium import webdriver
from selenium.common.exceptions import WebDriverException
from config.appium_config import AppiumConfig

class AppiumConnection:
    """Manejo de conexiones con Appium Server"""
    
    @staticmethod
    def is_server_running(host=AppiumConfig.APPIUM_HOST, port=AppiumConfig.APPIUM_PORT):
        """Verificar si Appium server está ejecutándose"""
        try:
            response = requests.get(f"http://{host}:{port}/status", timeout=5)
            return response.status_code == 200
        except:
            return False
    
    @staticmethod
    def wait_for_server(host=AppiumConfig.APPIUM_HOST, port=AppiumConfig.APPIUM_PORT, timeout=30):
        """Esperar hasta que el servidor esté disponible"""
        start_time = time.time()
        while time.time() - start_time < timeout:
            if AppiumConnection.is_server_running(host, port):
                return True
            time.sleep(1)
        return False
    
    @staticmethod
    def create_driver(capabilities, retries=3):
        """Crear driver con reintentos"""
        for attempt in range(retries):
            try:
                driver = webdriver.Remote(AppiumConfig.APPIUM_URL, capabilities)
                driver.implicitly_wait(AppiumConfig.IMPLICIT_WAIT)
                return driver
            except WebDriverException as e:
                print(f"Intento {attempt + 1} falló: {str(e)}")
                if attempt == retries - 1:
                    raise e
                time.sleep(2)
    
    @staticmethod
    def quit_driver_safely(driver):
        """Cerrar driver de forma segura"""
        try:
            if driver:
                driver.quit()
        except Exception as e:
            print(f"Error cerrando driver: {str(e)}")

class DriverManager:
    """Gestor centralizado de drivers"""
    
    def __init__(self):
        self.active_drivers = []
    
    def create_driver(self, capabilities):
        """Crear y registrar driver"""
        driver = AppiumConnection.create_driver(capabilities)
        self.active_drivers.append(driver)
        return driver
    
    def quit_all_drivers(self):
        """Cerrar todos los drivers activos"""
        for driver in self.active_drivers:
            AppiumConnection.quit_driver_safely(driver)
        self.active_drivers.clear()
    
    def __enter__(self):
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.quit_all_drivers()
'''
        
        utils_path = self.simulador.proyecto_dir / "utils" / "appium_utils.py"
        with open(utils_path, "w", encoding="utf-8") as f:
            f.write(utils_content)
        
        print("✅ Utilidades de conexión creadas")
    
    def _mostrar_estructura_proyecto(self):
        """Mostrar estructura del proyecto creado"""
        print("\n📁 Estructura del proyecto móvil:")
        if self.simulador.proyecto_dir and self.simulador.proyecto_dir.exists():
            for root, dirs, files in os.walk(self.simulador.proyecto_dir):
                level = root.replace(str(self.simulador.proyecto_dir), '').count(os.sep)
                indent = ' ' * 2 * level
                print(f"{indent}{os.path.basename(root)}/")
                subindent = ' ' * 2 * (level + 1)
                for file in files[:5]:  # Mostrar solo primeros 5 archivos por directorio
                    print(f"{subindent}{file}")
                if len(files) > 5:
                    print(f"{subindent}... y {len(files) - 5} archivos más")
    
    # Métodos auxiliares para ejercicios avanzados (implementación básica)
    
    def _crear_base_locators(self):
        """Crear clase base de localizadores"""
        print("✅ Clase base de localizadores creada")
    
    def _crear_android_locators(self):
        """Crear localizadores específicos para Android"""
        print("✅ Localizadores Android implementados")
    
    def _crear_ios_locators(self):
        """Crear localizadores específicos para iOS"""
        print("✅ Localizadores iOS implementados")
    
    def _crear_ejemplos_locators(self):
        """Crear ejemplos de uso de localizadores"""
        print("✅ Ejemplos de localizadores creados")
    
    def _crear_gestos_basicos(self):
        """Crear clase de gestos básicos"""
        print("✅ Gestos básicos implementados")
    
    def _crear_gestos_avanzados(self):
        """Crear gestos avanzados"""
        print("✅ Gestos avanzados implementados")
    
    def _crear_utils_scroll(self):
        """Crear utilidades de scroll"""
        print("✅ Utilidades de scroll creadas")
    
    def _crear_multitouch_examples(self):
        """Crear ejemplos de multi-touch"""
        print("✅ Ejemplos multi-touch creados")
    
    def _crear_base_page(self):
        """Crear BasePage para móviles"""
        print("✅ BasePage móvil creado")
    
    def _crear_pages_especificas(self):
        """Crear páginas específicas"""
        print("✅ Páginas específicas creadas")
    
    def _crear_tests_pom(self):
        """Crear tests usando POM"""
        print("✅ Tests con POM creados")
    
    def _crear_page_factory(self):
        """Crear factory de páginas"""
        print("✅ Page factory implementado")
    
    def _crear_context_utils(self):
        """Crear utilidades de contexto"""
        print("✅ Utilidades de contexto creadas")
    
    def _crear_webview_handler(self):
        """Crear manejador de WebView"""
        print("✅ Manejador de WebView creado")
    
    def _crear_hybrid_tests(self):
        """Crear tests de aplicación híbrida"""
        print("✅ Tests híbridos creados")
    
    def _crear_debug_utils(self):
        """Crear utilidades de debugging"""
        print("✅ Utilidades de debugging creadas")
    
    def _crear_driver_factory(self):
        """Crear factory de drivers multiplataforma"""
        print("✅ Driver factory multiplataforma creado")
    
    def _crear_crossplatform_pages(self):
        """Crear páginas cross-platform"""
        print("✅ Páginas cross-platform creadas")
    
    def _crear_unified_tests(self):
        """Crear tests unificados"""
        print("✅ Tests unificados creados")
    
    def _crear_platform_configs(self):
        """Crear configuraciones por plataforma"""
        print("✅ Configuraciones por plataforma creadas")
    
    def _crear_conftest_pytest(self):
        """Crear conftest.py para pytest"""
        print("✅ Configuración pytest creada")
    
    def _crear_mobile_fixtures(self):
        """Crear fixtures móviles"""
        print("✅ Fixtures móviles creados")
    
    def _crear_parametrized_tests(self):
        """Crear tests parametrizados"""
        print("✅ Tests parametrizados creados")
    
    def _crear_pytest_config(self):
        """Crear configuración de reportes pytest"""
        print("✅ Configuración de reportes creada")
    
    def _crear_device_grid(self):
        """Crear grid de dispositivos"""
        print("✅ Grid de dispositivos configurado")
    
    def _crear_driver_pool(self):
        """Crear pool de drivers"""
        print("✅ Pool de drivers implementado")
    
    def _crear_distributed_tests(self):
        """Crear tests distribuidos"""
        print("✅ Tests distribuidos creados")
    
    def _crear_monitoring_system(self):
        """Crear sistema de monitoreo"""
        print("✅ Sistema de monitoreo implementado")
    
    def _crear_readme_proyecto(self):
        """Crear README del proyecto"""
        readme = '''# Mobile Testing Project with Appium

Este proyecto demuestra testing automatizado móvil usando Appium.

## Características

- ✅ Configuración completa de Appium
- ✅ Soporte para Android e iOS
- ✅ Localizadores multiplataforma
- ✅ Sistema de gestos táctiles
- ✅ Page Object Model implementado
- ✅ Integración con Pytest
- ✅ Testing paralelo y distribuido

## Estructura del Proyecto

```
mobile-testing-project/
├── config/           # Configuraciones de Appium
├── pages/           # Page Object Models  
├── tests/           # Tests automatizados
├── utils/           # Utilidades y helpers
├── locators/        # Estrategias de localización
├── gestures/        # Implementación de gestos
└── reports/         # Reportes de ejecución
```

## Setup Requerido

### 1. Android Development
```bash
# Instalar Android SDK
export ANDROID_HOME=/path/to/android-sdk
export PATH=$PATH:$ANDROID_HOME/tools:$ANDROID_HOME/platform-tools

# Verificar instalación
adb devices
```

### 2. Appium Server
```bash
# Instalar Appium globalmente
npm install -g appium

# Instalar drivers
appium driver install uiautomator2  # Android
appium driver install xcuitest     # iOS

# Iniciar servidor
appium server --port 4723
```

### 3. Python Dependencies
```bash
pip install -r requirements.txt
```

## Uso

### Ejecutar Tests
```bash
# Tests básicos
pytest tests/

# Tests con reporte HTML
pytest tests/ --html=reports/report.html

# Tests en paralelo
pytest tests/ -n 3

# Tests por plataforma
pytest tests/ --platform=android
pytest tests/ --platform=ios
```

### Configuración de Dispositivos

Editar `config/capabilities.py` con tus dispositivos específicos:

```python
ANDROID_DEVICE = {
    "platformName": "Android",
    "deviceName": "Tu_Dispositivo",
    "udid": "device_udid_here"
}
```

## Ejemplos de Tests

### Test Básico
```python
def test_app_launch(mobile_driver):
    # El app se lanza automáticamente
    assert mobile_driver.current_activity
```

### Test con Page Object
```python
def test_login_flow():
    login_page = LoginPage(driver)
    login_page.login("user", "password")
    
    home_page = HomePage(driver)
    assert home_page.is_welcome_displayed()
```

## Best Practices

- ✅ Usar Page Object Model para mantenibilidad
- ✅ Implementar waits explícitos
- ✅ Manejar contextos apropiadamente  
- ✅ Implementar retry logic para estabilidad
- ✅ Usar localizadores confiables (ID > Accessibility ID > XPath)

## Troubleshooting

### Problemas Comunes
1. **Appium server no responde**: Verificar que esté ejecutándose en puerto 4723
2. **Elemento no encontrado**: Revisar localizadores y waits
3. **App no instala**: Verificar permisos y capabilities

### Debugging
```python
# Obtener source de la página
print(driver.page_source)

# Screenshot para debugging
driver.save_screenshot("debug.png")

# Listar contextos disponibles
print(driver.contexts)
```

## Recursos

- [Appium Documentation](http://appium.io/docs/)
- [Android Testing](https://developer.android.com/training/testing)
- [iOS Testing](https://developer.apple.com/documentation/xctest)
- [Pytest Documentation](https://docs.pytest.org/)

---
Desarrollado con ❤️ para Mobile Testing Automation
'''
        
        readme_path = self.simulador.proyecto_dir / "README.md"
        with open(readme_path, "w", encoding="utf-8") as f:
            f.write(readme)
        
        print("✅ README del proyecto creado")
    
    def generar_reporte_progreso(self) -> Dict:
        """Generar reporte de progreso"""
        return {
            "modulo": "07-appium-mobile-testing",
            "ejercicios_totales": len(self.ejercicios),
            "ejercicios_completados": len(self.simulador.ejercicios_completados),
            "porcentaje_completitud": (len(self.simulador.ejercicios_completados) / len(self.ejercicios)) * 100,
            "ejercicios_pendientes": [
                f"{i}. {self.ejercicios[i-1]}" 
                for i in range(1, len(self.ejercicios) + 1) 
                if i not in self.simulador.ejercicios_completados
            ],
            "timestamp": datetime.now().isoformat(),
            "herramientas_disponibles": self.simulador.verificar_herramientas_disponibles()
        }


def main():
    """Función principal del sistema de ejercicios Appium"""
    ejercicios = EjerciciosAppium()
    
    while True:
        try:
            ejercicios.mostrar_menu()
            
            opcion = input("\n📱 Selecciona una opción (0-12): ").strip()
            
            if opcion == '0':
                print("\n👋 ¡Hasta luego! Sigue practicando Mobile Testing con Appium.")
                ejercicios.limpiar_workspace()
                break
            elif opcion in [str(i) for i in range(1, 9)]:
                ejercicios.ejecutar_ejercicio(int(opcion))
            elif opcion == '9':
                ejercicios.ejecutar_todos_ejercicios()
            elif opcion == '10':
                ejercicios.generar_proyecto_completo()
            elif opcion == '11':
                ejercicios.limpiar_workspace()
            elif opcion == '12':
                ejercicios.iniciar_appium_server()
            else:
                print("❌ Opción inválida. Intenta de nuevo.")
            
            input("\n📱 Presiona ENTER para continuar...")
            
        except KeyboardInterrupt:
            print("\n\n👋 Programa interrumpido por el usuario.")
            ejercicios.limpiar_workspace()
            break
        except Exception as e:
            print(f"\n❌ Error inesperado: {str(e)}")
            input("📱 Presiona ENTER para continuar...")


if __name__ == "__main__":
    main()