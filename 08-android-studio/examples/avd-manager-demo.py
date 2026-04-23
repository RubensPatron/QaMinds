#!/usr/bin/env python3
"""
AVD Manager Demo
Demostración de gestión avanzada de Android Virtual Devices
"""

import os
import sys
import subprocess
import platform
import json
import time
from pathlib import Path
from typing import Dict, List, Optional, Tuple


class AVDManager:
    """
    Gestión avanzada de Android Virtual Devices
    """
    
    def __init__(self):
        self.system = platform.system()
        self.android_home = self._detect_android_home()
        self.avdmanager_path = self._get_avdmanager_path()
        self.emulator_path = self._get_emulator_path()
        
        # Configuraciones de AVD predefinidas
        self.avd_configs = {
            "testing_phone": {
                "name": "TestPhone_API33",
                "package": "system-images;android-33;google_apis;x86_64",
                "device": "pixel_4",
                "description": "Teléfono optimizado para testing automatizado",
                "ram": "4096",
                "heap": "512",
                "sdcard": "512M"
            },
            "testing_tablet": {
                "name": "TestTablet_API33", 
                "package": "system-images;android-33;google_apis;x86_64",
                "device": "pixel_c",
                "description": "Tablet para testing de interfaces grandes",
                "ram": "6144",
                "heap": "1024",
                "sdcard": "1024M"
            },
            "low_spec": {
                "name": "LowSpec_API30",
                "package": "system-images;android-30;google_apis;x86_64",
                "device": "Nexus_5X",
                "description": "Dispositivo de bajas especificaciones",
                "ram": "2048",
                "heap": "256", 
                "sdcard": "256M"
            },
            "high_spec": {
                "name": "HighSpec_API33",
                "package": "system-images;android-33;google_apis;x86_64",
                "device": "pixel_6_pro",
                "description": "Dispositivo de altas especificaciones",
                "ram": "8192",
                "heap": "1024",
                "sdcard": "2048M"
            }
        }
    
    def _detect_android_home(self) -> Optional[str]:
        """Detectar ANDROID_HOME"""
        android_home = os.environ.get('ANDROID_HOME')
        if android_home and os.path.exists(android_home):
            return android_home
        
        # Rutas comunes
        common_paths = []
        if self.system == "Windows":
            user = os.path.expanduser("~")
            common_paths = [
                os.path.join(user, "AppData", "Local", "Android", "Sdk"),
                "C:\\Android\\Sdk"
            ]
        elif self.system == "Darwin":
            user = os.path.expanduser("~")
            common_paths = [
                os.path.join(user, "Library", "Android", "sdk")
            ]
        else:
            user = os.path.expanduser("~")
            common_paths = [
                os.path.join(user, "Android", "Sdk")
            ]
        
        for path in common_paths:
            if os.path.exists(path):
                return path
        
        return None
    
    def _get_avdmanager_path(self) -> Optional[str]:
        """Obtener path del avdmanager"""
        if not self.android_home:
            return None
        
        avdmanager_path = os.path.join(self.android_home, "cmdline-tools", "latest", "bin", "avdmanager")
        if self.system == "Windows":
            avdmanager_path += ".bat"
        
        return avdmanager_path if os.path.exists(avdmanager_path) else None
    
    def _get_emulator_path(self) -> Optional[str]:
        """Obtener path del emulador"""
        if not self.android_home:
            return None
        
        emulator_path = os.path.join(self.android_home, "emulator", "emulator")
        if self.system == "Windows":
            emulator_path += ".exe"
        
        return emulator_path if os.path.exists(emulator_path) else None
    
    def list_available_system_images(self) -> List[Dict]:
        """Listar system images disponibles"""
        print("📦 Listando system images disponibles...")
        
        if not self.avdmanager_path:
            print("  ❌ avdmanager no disponible")
            return []
        
        try:
            result = subprocess.run([self.avdmanager_path, "list", "target"], 
                                  capture_output=True, text=True)
            
            system_images = []
            lines = result.stdout.split('\n')
            
            for line in lines:
                if 'system-images' in line:
                    parts = line.strip().split()
                    if len(parts) > 1:
                        system_images.append({
                            "id": parts[0],
                            "name": ' '.join(parts[1:]) if len(parts) > 1 else parts[0],
                            "installed": "Installed" in line
                        })
            
            print(f"  📦 {len(system_images)} system images encontradas")
            return system_images
            
        except Exception as e:
            print(f"  ❌ Error listando system images: {str(e)}")
            return []
    
    def list_existing_avds(self) -> List[Dict]:
        """Listar AVDs existentes"""
        print("🤖 Listando AVDs existentes...")
        
        if not self.avdmanager_path:
            print("  ❌ avdmanager no disponible")
            return []
        
        try:
            result = subprocess.run([self.avdmanager_path, "list", "avd"], 
                                  capture_output=True, text=True)
            
            avds = []
            lines = result.stdout.split('\n')
            current_avd = {}
            
            for line in lines:
                line = line.strip()
                if line.startswith('Name:'):
                    if current_avd:
                        avds.append(current_avd)
                    current_avd = {'name': line.split(':', 1)[1].strip()}
                elif line.startswith('Path:') and current_avd:
                    current_avd['path'] = line.split(':', 1)[1].strip()
                elif line.startswith('Target:') and current_avd:
                    current_avd['target'] = line.split(':', 1)[1].strip()
                elif line.startswith('Tag/ABI:') and current_avd:
                    current_avd['abi'] = line.split(':', 1)[1].strip()
            
            if current_avd:
                avds.append(current_avd)
            
            print(f"  🤖 {len(avds)} AVDs encontrados")
            for avd in avds:
                print(f"    • {avd.get('name', 'Unknown')} - {avd.get('target', 'Unknown')}")
            
            return avds
            
        except Exception as e:
            print(f"  ❌ Error listando AVDs: {str(e)}")
            return []
    
    def create_avd(self, config_name: str, custom_config: Dict = None) -> bool:
        """Crear AVD con configuración específica"""
        print(f"🛠️  Creando AVD: {config_name}...")
        
        if not self.avdmanager_path:
            print("  ❌ avdmanager no disponible")
            return False
        
        # Usar configuración predefinida o personalizada
        if custom_config:
            config = custom_config
        elif config_name in self.avd_configs:
            config = self.avd_configs[config_name]
        else:
            print(f"  ❌ Configuración '{config_name}' no encontrada")
            return False
        
        name = config["name"]
        package = config["package"]
        device = config.get("device", "pixel_4")
        
        print(f"  📱 Nombre: {name}")
        print(f"  📦 Package: {package}")
        print(f"  📱 Device: {device}")
        
        try:
            # Verificar si ya existe
            existing_avds = self.list_existing_avds()
            for avd in existing_avds:
                if avd.get('name') == name:
                    print(f"  ✅ AVD '{name}' ya existe")
                    return True
            
            # Crear AVD
            cmd = [
                self.avdmanager_path, "create", "avd",
                "--name", name,
                "--package", package,
                "--device", device
            ]
            
            # Configuraciones adicionales
            input_text = "no\n"  # No crear snapshot personalizado
            
            result = subprocess.run(cmd, capture_output=True, text=True, input=input_text)
            
            if result.returncode == 0:
                print(f"  ✅ AVD '{name}' creado exitosamente")
                
                # Aplicar configuraciones avanzadas
                self._apply_advanced_config(name, config)
                return True
            else:
                print(f"  ❌ Error creando AVD '{name}': {result.stderr}")
                return False
                
        except Exception as e:
            print(f"  ❌ Excepción creando AVD '{name}': {str(e)}")
            return False
    
    def _apply_advanced_config(self, avd_name: str, config: Dict):
        """Aplicar configuraciones avanzadas al AVD"""
        print(f"  ⚙️  Aplicando configuraciones avanzadas a {avd_name}...")
        
        # Encontrar archivo config.ini del AVD
        if not self.android_home:
            return
        
        avd_home = os.path.join(os.path.expanduser("~"), ".android", "avd")
        config_file = os.path.join(avd_home, f"{avd_name}.avd", "config.ini")
        
        if not os.path.exists(config_file):
            print(f"    ⚠️  Archivo config no encontrado: {config_file}")
            return
        
        try:
            # Leer configuración existente
            with open(config_file, 'r') as f:
                lines = f.readlines()
            
            # Aplicar configuraciones personalizadas
            custom_settings = {
                'hw.ramSize': config.get('ram', '4096'),
                'vm.heapSize': config.get('heap', '512'),
                'hw.keyboard': 'yes',
                'hw.gpu.enabled': 'yes',
                'hw.gpu.mode': 'swiftshader_indirect'
            }
            
            # Actualizar o agregar configuraciones
            updated_lines = []
            settings_added = set()
            
            for line in lines:
                key = line.split('=')[0].strip()
                if key in custom_settings:
                    updated_lines.append(f"{key}={custom_settings[key]}\n")
                    settings_added.add(key)
                else:
                    updated_lines.append(line)
            
            # Agregar configuraciones faltantes
            for key, value in custom_settings.items():
                if key not in settings_added:
                    updated_lines.append(f"{key}={value}\n")
            
            # Escribir configuración actualizada
            with open(config_file, 'w') as f:
                f.writelines(updated_lines)
            
            print("    ✅ Configuraciones avanzadas aplicadas")
            
        except Exception as e:
            print(f"    ❌ Error aplicando configuraciones: {str(e)}")
    
    def start_avd(self, avd_name: str, options: Dict = None) -> Optional[subprocess.Popen]:
        """Iniciar AVD con opciones específicas"""
        print(f"🚀 Iniciando AVD: {avd_name}...")
        
        if not self.emulator_path:
            print("  ❌ Emulator no disponible")
            return None
        
        # Opciones por defecto
        default_options = {
            'netdelay': 'none',
            'netspeed': 'full',
            'gpu': 'swiftshader_indirect',
            'no_audio': True,
            'no_snapshot': False
        }
        
        if options:
            default_options.update(options)
        
        # Construir comando
        cmd = [self.emulator_path, '-avd', avd_name]
        
        if default_options.get('netdelay'):
            cmd.extend(['-netdelay', default_options['netdelay']])
        if default_options.get('netspeed'):
            cmd.extend(['-netspeed', default_options['netspeed']])
        if default_options.get('gpu'):
            cmd.extend(['-gpu', default_options['gpu']])
        if default_options.get('no_audio'):
            cmd.append('-no-audio')
        if default_options.get('no_snapshot'):
            cmd.append('-no-snapshot')
        
        print(f"  🔧 Comando: {' '.join(cmd)}")
        
        try:
            # Iniciar emulador en background
            process = subprocess.Popen(cmd, 
                                     stdout=subprocess.DEVNULL,
                                     stderr=subprocess.DEVNULL)
            
            print(f"  ✅ AVD '{avd_name}' iniciado (PID: {process.pid})")
            return process
            
        except Exception as e:
            print(f"  ❌ Error iniciando AVD '{avd_name}': {str(e)}")
            return None
    
    def wait_for_device_ready(self, timeout: int = 120) -> bool:
        """Esperar a que el dispositivo esté listo"""
        print("⏳ Esperando que el dispositivo esté listo...")
        
        adb_path = os.path.join(self.android_home, "platform-tools", "adb")
        if self.system == "Windows":
            adb_path += ".exe"
        
        if not os.path.exists(adb_path):
            print("  ❌ ADB no disponible")
            return False
        
        start_time = time.time()
        
        while time.time() - start_time < timeout:
            try:
                # Verificar si hay dispositivos
                result = subprocess.run([adb_path, 'devices'], capture_output=True, text=True)
                devices = [line for line in result.stdout.split('\n') 
                          if 'device' in line and 'List' not in line]
                
                if devices:
                    # Verificar si el boot está completo
                    result = subprocess.run([adb_path, 'shell', 'getprop', 'sys.boot_completed'],
                                          capture_output=True, text=True)
                    
                    if result.stdout.strip() == '1':
                        print("  ✅ Dispositivo listo")
                        return True
                
                print("  ⏳ Esperando boot completo...")
                time.sleep(5)
                
            except Exception as e:
                print(f"  ⚠️  Error verificando dispositivo: {str(e)}")
                time.sleep(5)
        
        print("  ❌ Timeout esperando dispositivo")
        return False
    
    def delete_avd(self, avd_name: str) -> bool:
        """Eliminar AVD"""
        print(f"🗑️  Eliminando AVD: {avd_name}...")
        
        if not self.avdmanager_path:
            print("  ❌ avdmanager no disponible")
            return False
        
        try:
            result = subprocess.run([self.avdmanager_path, "delete", "avd", "-n", avd_name],
                                  capture_output=True, text=True)
            
            if result.returncode == 0:
                print(f"  ✅ AVD '{avd_name}' eliminado")
                return True
            else:
                print(f"  ❌ Error eliminando AVD '{avd_name}': {result.stderr}")
                return False
                
        except Exception as e:
            print(f"  ❌ Excepción eliminando AVD '{avd_name}': {str(e)}")
            return False
    
    def create_testing_suite(self):
        """Crear suite completa de AVDs para testing"""
        print("🧪 Creando suite de testing de AVDs...")
        
        # Crear AVDs para diferentes escenarios
        test_configs = [
            ("testing_phone", "Teléfono básico para testing"),
            ("low_spec", "Dispositivo de bajas especificaciones"),
            ("testing_tablet", "Tablet para testing de UI")
        ]
        
        created_count = 0
        for config_name, description in test_configs:
            print(f"\n📱 {description}")
            if self.create_avd(config_name):
                created_count += 1
        
        print(f"\n📊 Suite de testing: {created_count}/{len(test_configs)} AVDs creados")
        return created_count == len(test_configs)
    
    def demonstrate_avd_management(self):
        """Demostrar gestión completa de AVDs"""
        print("🎯 DEMOSTRACIÓN COMPLETA DE AVD MANAGEMENT")
        print("=" * 50)
        
        # 1. Verificar entorno
        if not self.android_home:
            print("❌ ANDROID_HOME no configurado")
            return False
        
        print(f"📁 ANDROID_HOME: {self.android_home}")
        print(f"🔧 AVDManager: {'✅' if self.avdmanager_path else '❌'}")
        print(f"🤖 Emulator: {'✅' if self.emulator_path else '❌'}")
        
        # 2. Listar estado actual
        print("\n🔍 Estado actual:")
        existing_avds = self.list_existing_avds()
        
        # 3. Crear suite de testing si no existe
        if len(existing_avds) == 0:
            print("\n🛠️  No se encontraron AVDs, creando suite de testing...")
            self.create_testing_suite()
        
        # 4. Listar AVDs finales
        print("\n📋 AVDs finales:")
        final_avds = self.list_existing_avds()
        
        # 5. Ejemplo de inicio de AVD
        if final_avds and self.emulator_path:
            avd_name = final_avds[0]['name']
            print(f"\n🚀 Ejemplo: Iniciar AVD '{avd_name}'")
            print("  (Este sería el comando para iniciar el emulador)")
            print(f"  Comando: {self.emulator_path} -avd {avd_name}")
        
        print("\n✅ Demostración completada")
        return True


def main():
    """Función principal"""
    print("🤖 AVD Manager Demo")
    print("Demostración de gestión avanzada de Android Virtual Devices")
    
    manager = AVDManager()
    
    try:
        success = manager.demonstrate_avd_management()
        
        if success:
            print("\n✅ Demo completada exitosamente")
            print("🎯 AVDs listos para testing automatizado")
        else:
            print("\n❌ Demo incompleta - revisa la configuración")
        
        return 0 if success else 1
        
    except KeyboardInterrupt:
        print("\n👋 Demo interrumpida por el usuario")
        return 1
    except Exception as e:
        print(f"\n❌ Error durante demo: {str(e)}")
        return 1


if __name__ == "__main__":
    sys.exit(main())