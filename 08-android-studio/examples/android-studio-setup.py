#!/usr/bin/env python3
"""
Android Studio Setup Automation
Automatización completa del setup de Android Studio para testing
"""

import os
import sys
import subprocess
import platform
import json
import time
from pathlib import Path
from typing import Dict, List, Optional


class AndroidStudioSetup:
    """
    Automatización del setup completo de Android Studio
    """
    
    def __init__(self):
        self.system = platform.system()
        self.android_home = None
        self.adb_path = None
        self.setup_config = self._load_default_config()
    
    def _load_default_config(self) -> Dict:
        """Cargar configuración por defecto"""
        return {
            "sdk_packages": [
                "platforms;android-33",
                "platforms;android-32", 
                "platforms;android-31",
                "build-tools;33.0.0",
                "build-tools;32.0.0",
                "platform-tools",
                "emulator",
                "system-images;android-33;google_apis;x86_64",
                "system-images;android-32;google_apis;x86_64",
                "extras;intel;Hardware_Accelerated_Execution_Manager"
            ],
            "avds": [
                {
                    "name": "Pixel_4_API_33",
                    "package": "system-images;android-33;google_apis;x86_64", 
                    "device": "pixel_4"
                },
                {
                    "name": "Testing_Device",
                    "package": "system-images;android-32;google_apis;x86_64",
                    "device": "pixel_3"
                }
            ]
        }
    
    def detect_android_home(self) -> Optional[str]:
        """Detectar ANDROID_HOME automáticamente"""
        # Variable de entorno
        android_home = os.environ.get('ANDROID_HOME')
        if android_home and os.path.exists(android_home):
            return android_home
        
        # Rutas típicas por sistema operativo
        common_paths = []
        
        if self.system == "Windows":
            user = os.path.expanduser("~")
            common_paths = [
                os.path.join(user, "AppData", "Local", "Android", "Sdk"),
                "C:\\Android\\Sdk"
            ]
        elif self.system == "Darwin":  # macOS
            user = os.path.expanduser("~")
            common_paths = [
                os.path.join(user, "Library", "Android", "sdk"),
                "/usr/local/android-sdk"
            ]
        else:  # Linux
            user = os.path.expanduser("~")
            common_paths = [
                os.path.join(user, "Android", "Sdk"),
                "/opt/android-sdk"
            ]
        
        for path in common_paths:
            if os.path.exists(path):
                return path
        
        return None
    
    def verify_prerequisites(self) -> Dict[str, bool]:
        """Verificar prerequisitos del sistema"""
        print("🔍 Verificando prerequisitos del sistema...")
        
        checks = {}
        
        # Java
        try:
            result = subprocess.run(['java', '-version'], capture_output=True)
            checks['java'] = result.returncode == 0
            if checks['java']:
                print("  ✅ Java disponible")
            else:
                print("  ❌ Java no disponible")
        except:
            checks['java'] = False
            print("  ❌ Java no encontrado")
        
        # Android Home
        self.android_home = self.detect_android_home()
        checks['android_home'] = self.android_home is not None
        if checks['android_home']:
            print(f"  ✅ ANDROID_HOME: {self.android_home}")
        else:
            print("  ❌ ANDROID_HOME no configurado")
        
        # ADB
        if self.android_home:
            adb_path = os.path.join(self.android_home, "platform-tools", "adb")
            if self.system == "Windows":
                adb_path += ".exe"
            
            if os.path.exists(adb_path):
                self.adb_path = adb_path
                checks['adb'] = True
                print("  ✅ ADB disponible")
            else:
                checks['adb'] = False
                print("  ❌ ADB no encontrado")
        else:
            checks['adb'] = False
        
        return checks
    
    def setup_environment_variables(self):
        """Configurar variables de entorno"""
        print("⚙️  Configurando variables de entorno...")
        
        if not self.android_home:
            print("  ❌ No se puede configurar sin ANDROID_HOME")
            return False
        
        # Crear scripts para configurar variables
        if self.system == "Windows":
            self._create_windows_env_script()
        else:
            self._create_unix_env_script()
        
        return True
    
    def _create_windows_env_script(self):
        """Crear script para Windows"""
        script_content = f"""@echo off
REM Android Studio Environment Setup
set ANDROID_HOME={self.android_home}
set PATH=%PATH%;%ANDROID_HOME%\\tools;%ANDROID_HOME%\\platform-tools;%ANDROID_HOME%\\build-tools\\33.0.0

echo Android Studio environment configured:
echo ANDROID_HOME=%ANDROID_HOME%
echo PATH updated with Android tools

REM Verify installation
adb version
"""
        
        with open("setup_android_env.bat", "w") as f:
            f.write(script_content)
        
        print("  ✅ Script Windows creado: setup_android_env.bat")
    
    def _create_unix_env_script(self):
        """Crear script para Unix/Linux/macOS"""
        script_content = f"""#!/bin/bash
# Android Studio Environment Setup
export ANDROID_HOME={self.android_home}
export PATH=$PATH:$ANDROID_HOME/tools:$ANDROID_HOME/platform-tools:$ANDROID_HOME/build-tools/33.0.0

echo "Android Studio environment configured:"
echo "ANDROID_HOME=$ANDROID_HOME"
echo "PATH updated with Android tools"

# Verify installation
adb version
"""
        
        with open("setup_android_env.sh", "w") as f:
            f.write(script_content)
        
        # Hacer ejecutable
        os.chmod("setup_android_env.sh", 0o755)
        
        print("  ✅ Script Unix creado: setup_android_env.sh")
    
    def install_sdk_packages(self) -> bool:
        """Instalar paquetes SDK necesarios"""
        print("📦 Instalando paquetes SDK...")
        
        if not self.android_home:
            print("  ❌ ANDROID_HOME no configurado")
            return False
        
        sdkmanager_path = os.path.join(self.android_home, "cmdline-tools", "latest", "bin", "sdkmanager")
        if self.system == "Windows":
            sdkmanager_path += ".bat"
        
        if not os.path.exists(sdkmanager_path):
            print("  ❌ sdkmanager no encontrado")
            return False
        
        success_count = 0
        for package in self.setup_config["sdk_packages"]:
            print(f"  📦 Instalando {package}...")
            
            try:
                result = subprocess.run([sdkmanager_path, package], 
                                      capture_output=True, text=True, input="y\n")
                
                if result.returncode == 0:
                    print(f"    ✅ {package} instalado")
                    success_count += 1
                else:
                    print(f"    ❌ Error instalando {package}")
            except Exception as e:
                print(f"    ❌ Excepción instalando {package}: {str(e)}")
        
        print(f"📊 Paquetes instalados: {success_count}/{len(self.setup_config['sdk_packages'])}")
        return success_count > 0
    
    def create_avds(self) -> bool:
        """Crear Android Virtual Devices"""
        print("🤖 Creando AVDs...")
        
        if not self.android_home:
            print("  ❌ ANDROID_HOME no configurado")
            return False
        
        avdmanager_path = os.path.join(self.android_home, "cmdline-tools", "latest", "bin", "avdmanager")
        if self.system == "Windows":
            avdmanager_path += ".bat"
        
        if not os.path.exists(avdmanager_path):
            print("  ❌ avdmanager no encontrado")
            return False
        
        success_count = 0
        for avd_config in self.setup_config["avds"]:
            name = avd_config["name"]
            package = avd_config["package"]
            device = avd_config["device"]
            
            print(f"  🤖 Creando AVD {name}...")
            
            try:
                # Verificar si ya existe
                result = subprocess.run([avdmanager_path, "list", "avd", "-c"], 
                                      capture_output=True, text=True)
                
                if name in result.stdout:
                    print(f"    ✅ AVD {name} ya existe")
                    success_count += 1
                    continue
                
                # Crear AVD
                cmd = [
                    avdmanager_path, "create", "avd",
                    "--name", name,
                    "--package", package,
                    "--device", device
                ]
                
                result = subprocess.run(cmd, capture_output=True, text=True, input="no\n")
                
                if result.returncode == 0:
                    print(f"    ✅ AVD {name} creado")
                    success_count += 1
                else:
                    print(f"    ❌ Error creando AVD {name}")
                    
            except Exception as e:
                print(f"    ❌ Excepción creando AVD {name}: {str(e)}")
        
        print(f"📊 AVDs creados: {success_count}/{len(self.setup_config['avds'])}")
        return success_count > 0
    
    def verify_installation(self) -> Dict[str, any]:
        """Verificar instalación completa"""
        print("✅ Verificando instalación...")
        
        verification = {
            "android_home": self.android_home is not None,
            "adb_available": False,
            "devices_connected": 0,
            "avds_available": 0,
            "sdk_packages": []
        }
        
        # Verificar ADB
        if self.adb_path and os.path.exists(self.adb_path):
            try:
                result = subprocess.run([self.adb_path, "version"], capture_output=True)
                verification["adb_available"] = result.returncode == 0
                
                # Contar dispositivos conectados
                if verification["adb_available"]:
                    result = subprocess.run([self.adb_path, "devices"], capture_output=True, text=True)
                    devices = [line for line in result.stdout.split('\n') if 'device' in line and 'List' not in line]
                    verification["devices_connected"] = len(devices)
                    
            except:
                pass
        
        # Contar AVDs
        if self.android_home:
            avdmanager_path = os.path.join(self.android_home, "cmdline-tools", "latest", "bin", "avdmanager")
            if self.system == "Windows":
                avdmanager_path += ".bat"
            
            if os.path.exists(avdmanager_path):
                try:
                    result = subprocess.run([avdmanager_path, "list", "avd", "-c"], 
                                          capture_output=True, text=True)
                    avds = [line.strip() for line in result.stdout.split('\n') if line.strip()]
                    verification["avds_available"] = len(avds)
                except:
                    pass
        
        # Mostrar resultados
        print("📊 Resultados de verificación:")
        print(f"  📱 ANDROID_HOME: {'✅' if verification['android_home'] else '❌'}")
        print(f"  🔧 ADB: {'✅' if verification['adb_available'] else '❌'}")
        print(f"  📱 Dispositivos conectados: {verification['devices_connected']}")
        print(f"  🤖 AVDs disponibles: {verification['avds_available']}")
        
        return verification
    
    def create_test_project_structure(self):
        """Crear estructura de proyecto de testing"""
        print("📁 Creando estructura de proyecto de testing...")
        
        dirs = [
            "android-testing-project",
            "android-testing-project/app",
            "android-testing-project/app/src",
            "android-testing-project/app/src/androidTest",
            "android-testing-project/config",
            "android-testing-project/scripts",
            "android-testing-project/reports"
        ]
        
        for dir_name in dirs:
            os.makedirs(dir_name, exist_ok=True)
        
        # Crear build.gradle básico
        build_gradle = '''android {
    compileSdkVersion 33
    
    defaultConfig {
        applicationId "com.example.testing"
        minSdkVersion 21
        targetSdkVersion 33
        versionCode 1
        versionName "1.0"
        
        testInstrumentationRunner "androidx.test.runner.AndroidJUnitRunner"
    }
    
    testOptions {
        execution 'ANDROIDX_TEST_ORCHESTRATOR'
    }
}

dependencies {
    implementation 'androidx.appcompat:appcompat:1.6.1'
    
    androidTestImplementation 'androidx.test:runner:1.5.2'
    androidTestImplementation 'androidx.test:rules:1.5.0'
    androidTestImplementation 'androidx.test.espresso:espresso-core:3.5.1'
    androidTestUtil 'androidx.test:orchestrator:1.4.2'
}
'''
        
        with open("android-testing-project/app/build.gradle", "w") as f:
            f.write(build_gradle)
        
        print("  ✅ Estructura de proyecto creada")
    
    def run_complete_setup(self):
        """Ejecutar setup completo"""
        print("🚀 INICIANDO SETUP COMPLETO DE ANDROID STUDIO")
        print("=" * 50)
        
        # 1. Verificar prerequisitos
        prereqs = self.verify_prerequisites()
        
        if not all([prereqs.get('java', False)]):
            print("❌ Prerequisitos no cumplidos. Instala Java primero.")
            return False
        
        # 2. Configurar variables de entorno
        if not self.setup_environment_variables():
            print("❌ Error configurando variables de entorno")
            return False
        
        # 3. Instalar paquetes SDK (si está disponible)
        if prereqs.get('android_home', False):
            self.install_sdk_packages()
            self.create_avds()
        else:
            print("⚠️  ANDROID_HOME no disponible - saltando instalación SDK")
        
        # 4. Crear estructura de proyecto
        self.create_test_project_structure()
        
        # 5. Verificar instalación final
        verification = self.verify_installation()
        
        print("\n🎉 SETUP COMPLETADO")
        print(f"📊 Resumen: {sum(1 for v in verification.values() if v)} componentes verificados")
        
        return True


def main():
    """Función principal"""
    print("🤖 Android Studio Setup Automation")
    print("Automatización del setup completo para desarrollo móvil")
    
    setup = AndroidStudioSetup()
    
    try:
        success = setup.run_complete_setup()
        
        if success:
            print("\n✅ Setup completado exitosamente")
            print("📱 Android Studio listo para desarrollo y testing")
        else:
            print("\n❌ Setup incompleto - revisa los errores")
        
        return 0 if success else 1
        
    except KeyboardInterrupt:
        print("\n👋 Setup interrumpido por el usuario")
        return 1
    except Exception as e:
        print(f"\n❌ Error durante setup: {str(e)}")
        return 1


if __name__ == "__main__":
    sys.exit(main())