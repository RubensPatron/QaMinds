#!/usr/bin/env python3
"""
Device Debugging Configuration
Configuración avanzada para debugging de dispositivos Android reales y virtuales
"""

import os
import sys
import subprocess
import platform
import json
import time
from pathlib import Path
from typing import Dict, List, Optional, Tuple


class DeviceDebuggingConfig:
    """
    Configuración y herramientas para debugging de dispositivos Android
    """
    
    def __init__(self):
        self.system = platform.system()
        self.android_home = self._detect_android_home()
        self.adb_path = self._get_adb_path()
        self.logcat_filters = self._setup_default_filters()
    
    def _detect_android_home(self) -> Optional[str]:
        """Detectar ANDROID_HOME automáticamente"""
        android_home = os.environ.get('ANDROID_HOME')
        if android_home and os.path.exists(android_home):
            return android_home
        
        # Rutas comunes por sistema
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
                os.path.join(user, "Library", "Android", "sdk")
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
    
    def _get_adb_path(self) -> Optional[str]:
        """Obtener path de ADB"""
        if not self.android_home:
            # Intentar encontrar en PATH
            try:
                result = subprocess.run(['adb', 'version'], capture_output=True)
                if result.returncode == 0:
                    return 'adb'
            except:
                pass
            return None
        
        adb_path = os.path.join(self.android_home, "platform-tools", "adb")
        if self.system == "Windows":
            adb_path += ".exe"
        
        return adb_path if os.path.exists(adb_path) else None
    
    def _setup_default_filters(self) -> Dict[str, str]:
        """Configurar filtros por defecto de Logcat"""
        return {
            "errors": "*:E",
            "warnings": "*:W", 
            "info": "*:I",
            "debug": "*:D",
            "activity": "ActivityManager:I *:S",
            "system": "System.out:I *:S",
            "crashes": "AndroidRuntime:E *:S"
        }
    
    def get_connected_devices(self) -> List[Dict[str, str]]:
        """Obtener lista de dispositivos conectados"""
        if not self.adb_path:
            print("❌ ADB no disponible")
            return []
        
        try:
            result = subprocess.run([self.adb_path, 'devices', '-l'], 
                                  capture_output=True, text=True)
            
            devices = []
            lines = result.stdout.strip().split('\n')[1:]  # Skip header
            
            for line in lines:
                if line.strip() and 'device' in line:
                    parts = line.split()
                    device_info = {
                        'id': parts[0],
                        'status': parts[1] if len(parts) > 1 else 'unknown'
                    }
                    
                    # Parse device details
                    if len(parts) > 2:
                        for part in parts[2:]:
                            if ':' in part:
                                key, value = part.split(':', 1)
                                device_info[key] = value
                    
                    devices.append(device_info)
            
            return devices
            
        except Exception as e:
            print(f"❌ Error obteniendo dispositivos: {str(e)}")
            return []
    
    def get_device_properties(self, device_id: str = None) -> Dict[str, str]:
        """Obtener propiedades detalladas del dispositivo"""
        if not self.adb_path:
            return {}
        
        cmd = [self.adb_path]
        if device_id:
            cmd.extend(['-s', device_id])
        
        properties = {}
        
        # Propiedades importantes para debugging
        important_props = [
            ('android_version', 'ro.build.version.release'),
            ('api_level', 'ro.build.version.sdk'),
            ('manufacturer', 'ro.product.manufacturer'),
            ('model', 'ro.product.model'),
            ('device', 'ro.product.device'),
            ('cpu_abi', 'ro.product.cpu.abi'),
            ('debuggable', 'ro.debuggable'),
            ('secure', 'ro.secure'),
            ('build_type', 'ro.build.type'),
            ('screen_density', 'ro.sf.lcd_density')
        ]
        
        try:
            for prop_name, prop_key in important_props:
                result = subprocess.run(cmd + ['shell', 'getprop', prop_key], 
                                      capture_output=True, text=True)
                if result.returncode == 0:
                    properties[prop_name] = result.stdout.strip()
            
            return properties
            
        except Exception as e:
            print(f"❌ Error obteniendo propiedades: {str(e)}")
            return {}
    
    def enable_usb_debugging_guide(self):
        """Mostrar guía para habilitar USB debugging"""
        print("🔧 GUÍA: HABILITAR USB DEBUGGING")
        print("=" * 50)
        print("📱 En el dispositivo Android:")
        print("1. Ir a Configuración > Acerca del teléfono")
        print("2. Tocar 'Número de compilación' 7 veces")
        print("3. Volver atrás e ir a 'Opciones de desarrollador'")
        print("4. Activar 'Depuración por USB'")
        print("5. Conectar dispositivo por USB")
        print("6. Aceptar el diálogo de autorización en el dispositivo")
        
        print("\n🔍 VERIFICACIÓN:")
        devices = self.get_connected_devices()
        if devices:
            print(f"✅ {len(devices)} dispositivo(s) detectado(s):")
            for device in devices:
                print(f"  • {device['id']} - {device['status']}")
        else:
            print("❌ No se detectaron dispositivos")
            print("   Verifica conexión USB y permisos")
    
    def setup_wireless_debugging(self, device_id: str = None):
        """Configurar debugging wireless (Android 11+)"""
        if not self.adb_path:
            print("❌ ADB no disponible")
            return False
        
        print("📶 CONFIGURANDO WIRELESS DEBUGGING")
        print("=" * 40)
        
        cmd = [self.adb_path]
        if device_id:
            cmd.extend(['-s', device_id])
        
        try:
            # Habilitar modo TCP/IP
            print("1. Habilitando modo TCP/IP en puerto 5555...")
            result = subprocess.run(cmd + ['tcpip', '5555'], capture_output=True, text=True)
            
            if result.returncode != 0:
                print(f"❌ Error habilitando TCP/IP: {result.stderr}")
                return False
            
            print("✅ Modo TCP/IP habilitado")
            
            # Obtener IP del dispositivo
            print("2. Obteniendo IP del dispositivo...")
            result = subprocess.run(cmd + ['shell', 'ip', 'route'], capture_output=True, text=True)
            
            device_ip = None
            if result.returncode == 0:
                for line in result.stdout.split('\n'):
                    if 'wlan0' in line and 'src' in line:
                        parts = line.split()
                        for i, part in enumerate(parts):
                            if part == 'src' and i + 1 < len(parts):
                                device_ip = parts[i + 1]
                                break
            
            if device_ip:
                print(f"✅ IP del dispositivo: {device_ip}")
                
                print("3. Conectando via WiFi...")
                time.sleep(2)  # Esperar a que se aplique TCP/IP
                
                result = subprocess.run([self.adb_path, 'connect', f"{device_ip}:5555"], 
                                      capture_output=True, text=True)
                
                if result.returncode == 0:
                    print(f"✅ Conectado via WiFi: {device_ip}:5555")
                    print("💡 Ahora puedes desconectar el cable USB")
                    return True
                else:
                    print(f"❌ Error conectando via WiFi: {result.stderr}")
            else:
                print("❌ No se pudo obtener IP del dispositivo")
                
        except Exception as e:
            print(f"❌ Error configurando wireless: {str(e)}")
        
        return False
    
    def start_logcat_monitoring(self, device_id: str = None, filter_name: str = "info"):
        """Iniciar monitoreo de logcat con filtros"""
        if not self.adb_path:
            print("❌ ADB no disponible")
            return None
        
        cmd = [self.adb_path]
        if device_id:
            cmd.extend(['-s', device_id])
        
        filter_str = self.logcat_filters.get(filter_name, "*:I")
        
        print(f"📊 INICIANDO LOGCAT MONITORING")
        print(f"Dispositivo: {device_id if device_id else 'default'}")
        print(f"Filtro: {filter_name} ({filter_str})")
        print("Presiona Ctrl+C para parar...")
        print("-" * 50)
        
        try:
            # Limpiar buffer previo
            subprocess.run(cmd + ['logcat', '-c'], capture_output=True)
            
            # Iniciar logcat
            process = subprocess.Popen(cmd + ['logcat', filter_str], 
                                     stdout=subprocess.PIPE, 
                                     stderr=subprocess.PIPE,
                                     text=True,
                                     bufsize=1,
                                     universal_newlines=True)
            
            return process
            
        except Exception as e:
            print(f"❌ Error iniciando logcat: {str(e)}")
            return None
    
    def capture_screenshot(self, device_id: str = None, filename: str = None) -> Optional[str]:
        """Capturar screenshot para debugging"""
        if not self.adb_path:
            print("❌ ADB no disponible")
            return None
        
        cmd = [self.adb_path]
        if device_id:
            cmd.extend(['-s', device_id])
        
        if not filename:
            timestamp = int(time.time())
            filename = f"debug_screenshot_{timestamp}.png"
        
        try:
            # Capturar screenshot en dispositivo
            device_path = f"/sdcard/{filename}"
            
            print(f"📸 Capturando screenshot...")
            result = subprocess.run(cmd + ['shell', 'screencap', '-p', device_path], 
                                  capture_output=True)
            
            if result.returncode == 0:
                # Descargar screenshot
                result = subprocess.run(cmd + ['pull', device_path, filename], 
                                      capture_output=True)
                
                if result.returncode == 0:
                    # Limpiar archivo temporal
                    subprocess.run(cmd + ['shell', 'rm', device_path], capture_output=True)
                    print(f"✅ Screenshot guardado: {filename}")
                    return filename
            
            print("❌ Error capturando screenshot")
            return None
            
        except Exception as e:
            print(f"❌ Error: {str(e)}")
            return None
    
    def get_app_info(self, package_name: str, device_id: str = None) -> Dict[str, any]:
        """Obtener información detallada de una app"""
        if not self.adb_path:
            return {}
        
        cmd = [self.adb_path]
        if device_id:
            cmd.extend(['-s', device_id])
        
        app_info = {}
        
        try:
            # Información básica del paquete
            result = subprocess.run(cmd + ['shell', 'pm', 'dump', package_name], 
                                  capture_output=True, text=True)
            
            if result.returncode == 0:
                output = result.stdout
                
                # Extraer información clave
                for line in output.split('\n'):
                    if 'versionName=' in line:
                        app_info['version_name'] = line.split('versionName=')[1].strip()
                    elif 'versionCode=' in line:
                        app_info['version_code'] = line.split('versionCode=')[1].split()[0]
                    elif 'installerPackageName=' in line:
                        app_info['installer'] = line.split('installerPackageName=')[1].strip()
                    elif 'firstInstallTime=' in line:
                        app_info['first_install'] = line.split('firstInstallTime=')[1].strip()
            
            # Verificar si está corriendo
            result = subprocess.run(cmd + ['shell', 'pidof', package_name], 
                                  capture_output=True, text=True)
            app_info['running'] = result.returncode == 0 and result.stdout.strip()
            
            # Obtener uso de memoria si está corriendo
            if app_info.get('running'):
                result = subprocess.run(cmd + ['shell', 'dumpsys', 'meminfo', package_name], 
                                      capture_output=True, text=True)
                
                if result.returncode == 0:
                    for line in result.stdout.split('\n'):
                        if 'TOTAL' in line and 'pss' in line.lower():
                            parts = line.split()
                            if len(parts) > 1:
                                app_info['memory_pss'] = f"{parts[1]} kB"
                                break
            
            return app_info
            
        except Exception as e:
            print(f"❌ Error obteniendo info de app: {str(e)}")
            return {}
    
    def create_debug_report(self, device_id: str = None) -> str:
        """Crear reporte completo de debugging"""
        print("📋 GENERANDO REPORTE DE DEBUGGING")
        print("=" * 40)
        
        report_lines = []
        report_lines.append("# ANDROID DEVICE DEBUG REPORT")
        report_lines.append(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}")
        report_lines.append(f"Device ID: {device_id if device_id else 'default'}")
        report_lines.append("")
        
        # Información del dispositivo
        print("📱 Obteniendo info del dispositivo...")
        device_props = self.get_device_properties(device_id)
        
        report_lines.append("## DEVICE INFORMATION")
        for prop_name, value in device_props.items():
            report_lines.append(f"- {prop_name}: {value}")
        report_lines.append("")
        
        # Dispositivos conectados
        print("🔗 Verificando conexiones...")
        devices = self.get_connected_devices()
        
        report_lines.append("## CONNECTED DEVICES")
        for device in devices:
            report_lines.append(f"- {device['id']}: {device['status']}")
        report_lines.append("")
        
        # Capturar screenshot
        print("📸 Capturando screenshot...")
        screenshot = self.capture_screenshot(device_id)
        
        if screenshot:
            report_lines.append(f"## SCREENSHOT")
            report_lines.append(f"Screenshot saved: {screenshot}")
            report_lines.append("")
        
        # Guardar reporte
        report_filename = f"debug_report_{int(time.time())}.md"
        with open(report_filename, 'w', encoding='utf-8') as f:
            f.write('\n'.join(report_lines))
        
        print(f"✅ Reporte generado: {report_filename}")
        return report_filename
    
    def run_debugging_demo(self):
        """Ejecutar demo completa de debugging"""
        print("🔧 DEMOSTRACIÓN COMPLETA DE DEVICE DEBUGGING")
        print("=" * 50)
        
        # 1. Verificar setup
        print("1. Verificando configuración...")
        if not self.android_home:
            print("   ⚠️  ANDROID_HOME no configurado")
        else:
            print(f"   ✅ ANDROID_HOME: {self.android_home}")
        
        if not self.adb_path:
            print("   ❌ ADB no disponible")
            return False
        else:
            print(f"   ✅ ADB: {self.adb_path}")
        
        # 2. Mostrar dispositivos
        print("\n2. Dispositivos conectados...")
        devices = self.get_connected_devices()
        
        if not devices:
            print("   📱 No hay dispositivos conectados")
            self.enable_usb_debugging_guide()
            return False
        
        device_id = devices[0]['id']
        print(f"   ✅ Usando dispositivo: {device_id}")
        
        # 3. Información del dispositivo
        print(f"\n3. Información del dispositivo {device_id}...")
        props = self.get_device_properties(device_id)
        
        key_props = ['android_version', 'api_level', 'manufacturer', 'model', 'debuggable']
        for prop in key_props:
            value = props.get(prop, 'N/A')
            print(f"   {prop}: {value}")
        
        # 4. Capturar screenshot
        print(f"\n4. Capturando screenshot de debugging...")
        screenshot = self.capture_screenshot(device_id)
        
        # 5. Generar reporte
        print(f"\n5. Generando reporte completo...")
        report = self.create_debug_report(device_id)
        
        print(f"\n🎉 DEMO DE DEBUGGING COMPLETADA")
        print(f"📋 Reporte: {report}")
        if screenshot:
            print(f"📸 Screenshot: {screenshot}")
        
        return True


def main():
    """Función principal"""
    print("🔧 Device Debugging Configuration")
    print("Herramientas avanzadas para debugging de dispositivos Android")
    
    debugger = DeviceDebuggingConfig()
    
    try:
        success = debugger.run_debugging_demo()
        
        if success:
            print("\n✅ Configuración de debugging completada")
            print("🚀 Listo para debugging avanzado de aplicaciones")
        else:
            print("\n⚠️  Configuración incompleta")
            print("📱 Verifica conexión de dispositivos y configuración")
        
        return 0 if success else 1
        
    except KeyboardInterrupt:
        print("\n👋 Demo interrumpida por el usuario")
        return 1
    except Exception as e:
        print(f"\n❌ Error durante configuración: {str(e)}")
        return 1


if __name__ == "__main__":
    sys.exit(main())