#!/usr/bin/env python3
"""
UI Testing Integration
Integración de Android Studio con frameworks de testing automatizado
"""

import os
import sys
import subprocess
import json
import time
from pathlib import Path
from typing import Dict, List, Optional, Any
import xml.etree.ElementTree as ET


class UITestingIntegration:
    """
    Integración completa para UI Testing con Android Studio
    """
    
    def __init__(self):
        self.android_home = os.environ.get('ANDROID_HOME')
        self.adb_path = self._get_adb_path()
        self.current_package = None
        self.test_results = []
    
    def _get_adb_path(self) -> Optional[str]:
        """Obtener path de ADB"""
        if not self.android_home:
            return None
        
        adb_path = os.path.join(self.android_home, "platform-tools", "adb")
        if os.name == 'nt':  # Windows
            adb_path += ".exe"
        
        return adb_path if os.path.exists(adb_path) else None
    
    def get_connected_devices(self) -> List[Dict]:
        """Obtener dispositivos conectados"""
        if not self.adb_path:
            return []
        
        try:
            result = subprocess.run([self.adb_path, 'devices', '-l'], 
                                  capture_output=True, text=True)
            
            devices = []
            for line in result.stdout.split('\n')[1:]:  # Skip header
                if line.strip() and 'device' in line:
                    parts = line.split()
                    device_info = {
                        'id': parts[0],
                        'status': parts[1],
                        'details': {}
                    }
                    
                    # Parse additional info
                    if len(parts) > 2:
                        for part in parts[2:]:
                            if ':' in part:
                                key, value = part.split(':', 1)
                                device_info['details'][key] = value
                    
                    devices.append(device_info)
            
            return devices
            
        except Exception as e:
            print(f"Error getting devices: {str(e)}")
            return []
    
    def get_device_info(self, device_id: str = None) -> Dict:
        """Obtener información detallada del dispositivo"""
        if not self.adb_path:
            return {}
        
        cmd = [self.adb_path]
        if device_id:
            cmd.extend(['-s', device_id])
        
        info = {}
        
        try:
            # Propiedades básicas del sistema
            properties = [
                ('android_version', 'ro.build.version.release'),
                ('api_level', 'ro.build.version.sdk'),
                ('manufacturer', 'ro.product.manufacturer'),
                ('model', 'ro.product.model'),
                ('device', 'ro.product.device'),
                ('cpu_abi', 'ro.product.cpu.abi'),
                ('screen_density', 'ro.sf.lcd_density'),
                ('screen_size', 'wm size')
            ]
            
            for key, prop in properties:
                if prop.startswith('wm '):
                    # Comando especial para wm
                    result = subprocess.run(cmd + ['shell', prop], 
                                          capture_output=True, text=True)
                else:
                    # Propiedad del sistema
                    result = subprocess.run(cmd + ['shell', 'getprop', prop], 
                                          capture_output=True, text=True)
                
                if result.returncode == 0:
                    info[key] = result.stdout.strip()
            
            # Información de memoria
            result = subprocess.run(cmd + ['shell', 'cat', '/proc/meminfo'], 
                                  capture_output=True, text=True)
            if result.returncode == 0:
                for line in result.stdout.split('\n'):
                    if 'MemTotal:' in line:
                        info['memory_total'] = line.split()[1] + ' kB'
                        break
            
            # Espacio de almacenamiento
            result = subprocess.run(cmd + ['shell', 'df', '/data'], 
                                  capture_output=True, text=True)
            if result.returncode == 0:
                lines = result.stdout.strip().split('\n')
                if len(lines) > 1:
                    parts = lines[1].split()
                    if len(parts) >= 4:
                        info['storage_total'] = parts[1]
                        info['storage_used'] = parts[2]
                        info['storage_available'] = parts[3]
            
            return info
            
        except Exception as e:
            print(f"Error getting device info: {str(e)}")
            return {}
    
    def capture_ui_hierarchy(self, device_id: str = None) -> Optional[str]:
        """Capturar jerarquía de UI actual"""
        if not self.adb_path:
            return None
        
        cmd = [self.adb_path]
        if device_id:
            cmd.extend(['-s', device_id])
        
        try:
            # Ejecutar uiautomator dump
            result = subprocess.run(cmd + ['shell', 'uiautomator', 'dump'], 
                                  capture_output=True, text=True)
            
            if result.returncode == 0:
                # Obtener el archivo XML
                result = subprocess.run(cmd + ['shell', 'cat', '/sdcard/window_dump.xml'], 
                                      capture_output=True, text=True)
                
                if result.returncode == 0:
                    return result.stdout
            
            return None
            
        except Exception as e:
            print(f"Error capturing UI hierarchy: {str(e)}")
            return None
    
    def find_ui_elements(self, xml_content: str, **criteria) -> List[Dict]:
        """Encontrar elementos UI por criterios"""
        if not xml_content:
            return []
        
        try:
            root = ET.fromstring(xml_content)
            elements = []
            
            # Buscar en todo el árbol XML
            for elem in root.iter():
                match = True
                element_info = {
                    'tag': elem.tag,
                    'attributes': dict(elem.attrib),
                    'xpath': self._get_element_xpath(elem, root)
                }
                
                # Verificar criterios de búsqueda
                for key, value in criteria.items():
                    attr_value = elem.get(key, '')
                    if value.lower() not in attr_value.lower():
                        match = False
                        break
                
                if match:
                    elements.append(element_info)
            
            return elements
            
        except Exception as e:
            print(f"Error parsing UI elements: {str(e)}")
            return []
    
    def _get_element_xpath(self, element: ET.Element, root: ET.Element) -> str:
        """Generar XPath para un elemento"""
        path = []
        current = element
        
        while current is not None and current != root:
            # Encontrar el padre
            parent = None
            for elem in root.iter():
                if current in list(elem):
                    parent = elem
                    break
            
            if parent is not None:
                # Contar hermanos del mismo tipo
                siblings = [e for e in parent if e.tag == current.tag]
                index = siblings.index(current) + 1
                
                if len(siblings) > 1:
                    path.insert(0, f"{current.tag}[{index}]")
                else:
                    path.insert(0, current.tag)
                
                current = parent
            else:
                break
        
        return "/" + "/".join(path) if path else f"/{element.tag}"
    
    def take_screenshot(self, device_id: str = None, filename: str = None) -> Optional[str]:
        """Tomar screenshot del dispositivo"""
        if not self.adb_path:
            return None
        
        cmd = [self.adb_path]
        if device_id:
            cmd.extend(['-s', device_id])
        
        if not filename:
            filename = f"screenshot_{int(time.time())}.png"
        
        try:
            # Tomar screenshot en el dispositivo
            device_path = f"/sdcard/{filename}"
            result = subprocess.run(cmd + ['shell', 'screencap', '-p', device_path], 
                                  capture_output=True)
            
            if result.returncode == 0:
                # Descargar screenshot
                result = subprocess.run(cmd + ['pull', device_path, filename], 
                                      capture_output=True)
                
                if result.returncode == 0:
                    # Limpiar archivo del dispositivo
                    subprocess.run(cmd + ['shell', 'rm', device_path], 
                                 capture_output=True)
                    return filename
            
            return None
            
        except Exception as e:
            print(f"Error taking screenshot: {str(e)}")
            return None
    
    def get_current_activity(self, device_id: str = None) -> Optional[str]:
        """Obtener actividad actual"""
        if not self.adb_path:
            return None
        
        cmd = [self.adb_path]
        if device_id:
            cmd.extend(['-s', device_id])
        
        try:
            result = subprocess.run(cmd + ['shell', 'dumpsys', 'activity', 'activities'], 
                                  capture_output=True, text=True)
            
            if result.returncode == 0:
                lines = result.stdout.split('\n')
                for line in lines:
                    if 'mResumedActivity' in line or 'mFocusedActivity' in line:
                        # Extraer nombre de actividad
                        parts = line.split()
                        for part in parts:
                            if '/' in part and not part.startswith('u0'):
                                return part.strip()
            
            return None
            
        except Exception as e:
            print(f"Error getting current activity: {str(e)}")
            return None
    
    def get_installed_packages(self, device_id: str = None) -> List[str]:
        """Obtener paquetes instalados"""
        if not self.adb_path:
            return []
        
        cmd = [self.adb_path]
        if device_id:
            cmd.extend(['-s', device_id])
        
        try:
            result = subprocess.run(cmd + ['shell', 'pm', 'list', 'packages'], 
                                  capture_output=True, text=True)
            
            if result.returncode == 0:
                packages = []
                for line in result.stdout.split('\n'):
                    if line.startswith('package:'):
                        package = line.replace('package:', '').strip()
                        packages.append(package)
                
                return sorted(packages)
            
            return []
            
        except Exception as e:
            print(f"Error getting packages: {str(e)}")
            return []
    
    def start_app(self, package_name: str, activity: str = None, device_id: str = None) -> bool:
        """Iniciar aplicación"""
        if not self.adb_path:
            return False
        
        cmd = [self.adb_path]
        if device_id:
            cmd.extend(['-s', device_id])
        
        try:
            if activity:
                component = f"{package_name}/{activity}"
            else:
                # Usar actividad principal
                component = package_name
            
            result = subprocess.run(cmd + ['shell', 'am', 'start', '-n', component], 
                                  capture_output=True, text=True)
            
            if result.returncode == 0:
                self.current_package = package_name
                return True
            else:
                # Intentar con monkey si no hay actividad específica
                result = subprocess.run(cmd + ['shell', 'monkey', '-p', package_name, '-c', 'android.intent.category.LAUNCHER', '1'], 
                                      capture_output=True, text=True)
                
                if result.returncode == 0:
                    self.current_package = package_name
                    return True
            
            return False
            
        except Exception as e:
            print(f"Error starting app: {str(e)}")
            return False
    
    def perform_tap(self, x: int, y: int, device_id: str = None) -> bool:
        """Realizar tap en coordenadas específicas"""
        if not self.adb_path:
            return False
        
        cmd = [self.adb_path]
        if device_id:
            cmd.extend(['-s', device_id])
        
        try:
            result = subprocess.run(cmd + ['shell', 'input', 'tap', str(x), str(y)], 
                                  capture_output=True)
            
            return result.returncode == 0
            
        except Exception as e:
            print(f"Error performing tap: {str(e)}")
            return False
    
    def send_text(self, text: str, device_id: str = None) -> bool:
        """Enviar texto al dispositivo"""
        if not self.adb_path:
            return False
        
        cmd = [self.adb_path]
        if device_id:
            cmd.extend(['-s', device_id])
        
        try:
            # Escapar texto para shell
            escaped_text = text.replace(' ', '%s').replace('&', '\\&')
            
            result = subprocess.run(cmd + ['shell', 'input', 'text', escaped_text], 
                                  capture_output=True)
            
            return result.returncode == 0
            
        except Exception as e:
            print(f"Error sending text: {str(e)}")
            return False
    
    def press_key(self, keycode: str, device_id: str = None) -> bool:
        """Presionar tecla específica"""
        if not self.adb_path:
            return False
        
        cmd = [self.adb_path]
        if device_id:
            cmd.extend(['-s', device_id])
        
        try:
            result = subprocess.run(cmd + ['shell', 'input', 'keyevent', keycode], 
                                  capture_output=True)
            
            return result.returncode == 0
            
        except Exception as e:
            print(f"Error pressing key: {str(e)}")
            return False
    
    def create_espresso_test_template(self, package_name: str) -> str:
        """Crear template básico de test Espresso"""
        template = f'''package {package_name};

import androidx.test.ext.junit.runners.AndroidJUnit4;
import androidx.test.rule.ActivityTestRule;
import androidx.test.espresso.Espresso;
import androidx.test.espresso.action.ViewActions;
import androidx.test.espresso.assertion.ViewAssertions;
import androidx.test.espresso.matcher.ViewMatchers;

import org.junit.Rule;
import org.junit.Test;
import org.junit.runner.RunWith;

@RunWith(AndroidJUnit4.class)
public class MainActivityTest {{
    
    @Rule
    public ActivityTestRule<MainActivity> activityRule = 
        new ActivityTestRule<>(MainActivity.class);
    
    @Test
    public void testUserInterface() {{
        // Verificar que elementos están visibles
        Espresso.onView(ViewMatchers.withId(R.id.button_main))
                .check(ViewAssertions.matches(ViewMatchers.isDisplayed()));
        
        // Realizar click
        Espresso.onView(ViewMatchers.withId(R.id.button_main))
                .perform(ViewActions.click());
        
        // Verificar resultado
        Espresso.onView(ViewMatchers.withId(R.id.text_result))
                .check(ViewAssertions.matches(
                    ViewMatchers.withText("Expected Result")));
    }}
    
    @Test
    public void testTextInput() {{
        // Ingresar texto
        Espresso.onView(ViewMatchers.withId(R.id.edit_input))
                .perform(ViewActions.typeText("Test Input"),
                        ViewActions.closeSoftKeyboard());
        
        // Verificar texto ingresado
        Espresso.onView(ViewMatchers.withId(R.id.edit_input))
                .check(ViewAssertions.matches(
                    ViewMatchers.withText("Test Input")));
    }}
}}'''
        
        return template
    
    def run_comprehensive_testing_demo(self):
        """Ejecutar demo completa de testing integration"""
        print("🧪 DEMOSTRACIÓN DE UI TESTING INTEGRATION")
        print("=" * 50)
        
        # 1. Verificar dispositivos conectados
        print("📱 Verificando dispositivos conectados...")
        devices = self.get_connected_devices()
        
        if not devices:
            print("  ❌ No hay dispositivos conectados")
            return False
        
        print(f"  ✅ {len(devices)} dispositivo(s) encontrado(s)")
        for device in devices:
            print(f"    • {device['id']} - {device['status']}")
        
        # Usar primer dispositivo disponible
        device_id = devices[0]['id']
        
        # 2. Obtener información del dispositivo
        print(f"\n📊 Información del dispositivo {device_id}...")
        device_info = self.get_device_info(device_id)
        
        key_info = ['android_version', 'api_level', 'manufacturer', 'model', 'screen_size']
        for key in key_info:
            value = device_info.get(key, 'N/A')
            print(f"  {key}: {value}")
        
        # 3. Capturar jerarquía de UI
        print(f"\n🎨 Capturando jerarquía de UI...")
        ui_xml = self.capture_ui_hierarchy(device_id)
        
        if ui_xml:
            print("  ✅ Jerarquía capturada")
            
            # Buscar elementos interesantes
            buttons = self.find_ui_elements(ui_xml, **{'class': 'Button'})
            texts = self.find_ui_elements(ui_xml, **{'class': 'TextView'})
            
            print(f"    • Botones encontrados: {len(buttons)}")
            print(f"    • Textos encontrados: {len(texts)}")
        else:
            print("  ❌ No se pudo capturar jerarquía")
        
        # 4. Tomar screenshot
        print(f"\n📸 Tomando screenshot...")
        screenshot_file = self.take_screenshot(device_id)
        
        if screenshot_file:
            print(f"  ✅ Screenshot guardado: {screenshot_file}")
        else:
            print("  ❌ Error tomando screenshot")
        
        # 5. Obtener actividad actual
        print(f"\n🎯 Obteniendo actividad actual...")
        current_activity = self.get_current_activity(device_id)
        
        if current_activity:
            print(f"  ✅ Actividad actual: {current_activity}")
        else:
            print("  ⚠️  No se pudo determinar actividad actual")
        
        # 6. Generar template de test
        print(f"\n📝 Generando template de test Espresso...")
        test_template = self.create_espresso_test_template("com.example.app.test")
        
        with open("EspressoTestTemplate.java", "w") as f:
            f.write(test_template)
        
        print("  ✅ Template creado: EspressoTestTemplate.java")
        
        # 7. Resumen
        print(f"\n📋 RESUMEN DE TESTING INTEGRATION:")
        print(f"  📱 Dispositivos disponibles: {len(devices)}")
        print(f"  🎨 UI Hierarchy: {'✅' if ui_xml else '❌'}")
        print(f"  📸 Screenshot: {'✅' if screenshot_file else '❌'}")
        print(f"  🎯 Activity Detection: {'✅' if current_activity else '❌'}")
        print(f"  📝 Test Template: ✅")
        
        print(f"\n✅ Demo de testing integration completada")
        return True


def main():
    """Función principal"""
    print("🧪 UI Testing Integration Demo")
    print("Integración de Android Studio con frameworks de testing")
    
    integration = UITestingIntegration()
    
    try:
        success = integration.run_comprehensive_testing_demo()
        
        if success:
            print("\n🎉 Integration demo completada exitosamente")
            print("🚀 Listo para testing automatizado avanzado")
        else:
            print("\n❌ Demo incompleta - verifica la configuración")
        
        return 0 if success else 1
        
    except KeyboardInterrupt:
        print("\n👋 Demo interrumpida por el usuario")
        return 1
    except Exception as e:
        print(f"\n❌ Error durante demo: {str(e)}")
        return 1


if __name__ == "__main__":
    sys.exit(main())