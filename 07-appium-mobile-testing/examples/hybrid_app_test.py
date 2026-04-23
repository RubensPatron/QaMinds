"""
Ejemplo de testing de aplicaciones híbridas con Appium
Demuestra manejo de contextos nativos y WebView
"""

from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


class HybridAppHandler:
    """Manejador para aplicaciones híbridas (nativa + web)"""
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)
        self.current_context = None
        self.available_contexts = []
        self._update_contexts()
    
    def _update_contexts(self):
        """Actualizar lista de contextos disponibles"""
        self.available_contexts = self.driver.contexts
        self.current_context = self.driver.current_context
        print(f"📱 Contextos disponibles: {self.available_contexts}")
        print(f"📍 Contexto actual: {self.current_context}")
    
    def switch_to_native(self):
        """Cambiar a contexto nativo"""
        if "NATIVE_APP" in self.available_contexts:
            self.driver.switch_to.context("NATIVE_APP")
            self.current_context = "NATIVE_APP"
            print("✅ Cambiado a contexto nativo")
            return True
        else:
            print("❌ Contexto nativo no disponible")
            return False
    
    def switch_to_webview(self, webview_name=None):
        """Cambiar a contexto WebView"""
        webview_contexts = [ctx for ctx in self.available_contexts if "WEBVIEW" in ctx]
        
        if not webview_contexts:
            print("❌ No hay contextos WebView disponibles")
            return False
        
        # Usar webview específico o el primero disponible
        target_webview = webview_name if webview_name else webview_contexts[0]
        
        if target_webview in webview_contexts:
            self.driver.switch_to.context(target_webview)
            self.current_context = target_webview
            print(f"✅ Cambiado a WebView: {target_webview}")
            return True
        else:
            print(f"❌ WebView {target_webview} no encontrado")
            return False
    
    def wait_for_webview(self, timeout=30):
        """Esperar a que aparezca un contexto WebView"""
        start_time = time.time()
        
        while time.time() - start_time < timeout:
            self._update_contexts()
            webview_contexts = [ctx for ctx in self.available_contexts if "WEBVIEW" in ctx]
            
            if webview_contexts:
                print(f"✅ WebView encontrado: {webview_contexts}")
                return webview_contexts[0]
            
            time.sleep(1)
        
        print(f"❌ Timeout esperando WebView después de {timeout} segundos")
        return None
    
    def get_current_url(self):
        """Obtener URL actual (solo en contexto web)"""
        if "WEBVIEW" in self.current_context:
            return self.driver.current_url
        else:
            print("⚠️ get_current_url solo funciona en contexto WebView")
            return None
    
    def execute_javascript(self, script):
        """Ejecutar JavaScript (solo en contexto web)"""
        if "WEBVIEW" in self.current_context:
            return self.driver.execute_script(script)
        else:
            print("⚠️ JavaScript solo funciona en contexto WebView")
            return None


class HybridAppTester:
    """Tester para aplicaciones híbridas"""
    
    def __init__(self, driver):
        self.driver = driver
        self.hybrid_handler = HybridAppHandler(driver)
        self.wait = WebDriverWait(driver, 15)
    
    def test_native_to_webview_navigation(self):
        """Test de navegación de nativo a WebView"""
        print("🧪 Test: Navegación Nativo -> WebView")
        
        # Empezar en contexto nativo
        self.hybrid_handler.switch_to_native()
        
        # Encontrar botón que abre WebView (ejemplo)
        try:
            webview_button = self.wait.until(
                EC.element_to_be_clickable((AppiumBy.ID, "com.example.app:id/webview_button"))
            )
            webview_button.click()
            print("✅ Botón WebView clickeado")
            
            # Esperar a que aparezca el WebView
            webview_context = self.hybrid_handler.wait_for_webview(timeout=15)
            
            if webview_context:
                # Cambiar al contexto WebView
                self.hybrid_handler.switch_to_webview(webview_context)
                
                # Verificar que estamos en WebView
                current_url = self.hybrid_handler.get_current_url()
                print(f"✅ URL actual en WebView: {current_url}")
                
                return True
            else:
                print("❌ WebView no apareció")
                return False
                
        except Exception as e:
            print(f"❌ Error en navegación: {str(e)}")
            return False
    
    def test_webview_interactions(self):
        """Test de interacciones en WebView"""
        print("🧪 Test: Interacciones en WebView")
        
        # Asegurar que estamos en WebView
        if "WEBVIEW" not in self.hybrid_handler.current_context:
            if not self.hybrid_handler.switch_to_webview():
                return False
        
        try:
            # Interactuar con elementos web usando localizadores CSS/XPath
            
            # Ejemplo: llenar formulario web
            email_field = self.wait.until(
                EC.presence_of_element_located((By.ID, "email"))
            )
            email_field.clear()
            email_field.send_keys("test@example.com")
            print("✅ Email ingresado")
            
            password_field = self.driver.find_element(By.ID, "password")
            password_field.clear()
            password_field.send_keys("password123")
            print("✅ Password ingresado")
            
            # Click en botón de submit
            submit_button = self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
            submit_button.click()
            print("✅ Formulario enviado")
            
            # Esperar respuesta
            time.sleep(3)
            
            # Verificar resultado usando JavaScript
            result = self.hybrid_handler.execute_javascript(
                "return document.querySelector('#result').textContent;"
            )
            
            if result:
                print(f"✅ Resultado obtenido: {result}")
                return True
            else:
                print("⚠️ No se encontró resultado")
                return False
                
        except Exception as e:
            print(f"❌ Error en interacciones WebView: {str(e)}")
            return False
    
    def test_webview_to_native_navigation(self):
        """Test de navegación de WebView a nativo"""
        print("🧪 Test: Navegación WebView -> Nativo")
        
        # Empezar en WebView
        if "WEBVIEW" not in self.hybrid_handler.current_context:
            if not self.hybrid_handler.switch_to_webview():
                return False
        
        try:
            # Buscar enlace o botón que regrese a nativo
            back_to_native_link = self.wait.until(
                EC.element_to_be_clickable((By.LINK_TEXT, "Back to App"))
            )
            back_to_native_link.click()
            print("✅ Link 'Back to App' clickeado")
            
            # Cambiar a contexto nativo
            self.hybrid_handler.switch_to_native()
            
            # Verificar que estamos de vuelta en nativo
            native_element = self.wait.until(
                EC.presence_of_element_located((AppiumBy.ID, "com.example.app:id/main_title"))
            )
            
            if native_element.is_displayed():
                print("✅ De vuelta en contexto nativo")
                return True
            else:
                print("❌ No se pudo regresar a nativo")
                return False
                
        except Exception as e:
            print(f"❌ Error regresando a nativo: {str(e)}")
            return False
    
    def test_mixed_context_workflow(self):
        """Test de flujo completo mezclando contextos"""
        print("🧪 Test: Flujo mixto de contextos")
        
        workflow_steps = [
            ("Iniciar en nativo", self._step_start_native),
            ("Abrir configuraciones", self._step_open_settings),
            ("Navegar a WebView", self._step_navigate_to_webview),
            ("Llenar formulario web", self._step_fill_web_form),
            ("Regresar a nativo", self._step_return_to_native),
            ("Verificar cambios", self._step_verify_changes)
        ]
        
        for step_name, step_function in workflow_steps:
            print(f"  📍 {step_name}...")
            
            if not step_function():
                print(f"  ❌ Falló en: {step_name}")
                return False
            
            print(f"  ✅ {step_name} completado")
            time.sleep(1)
        
        print("✅ Flujo mixto completado exitosamente")
        return True
    
    def _step_start_native(self):
        """Paso: Iniciar en contexto nativo"""
        return self.hybrid_handler.switch_to_native()
    
    def _step_open_settings(self):
        """Paso: Abrir configuraciones nativas"""
        try:
            settings_button = self.driver.find_element(AppiumBy.ID, "com.example.app:id/settings")
            settings_button.click()
            return True
        except:
            return False
    
    def _step_navigate_to_webview(self):
        """Paso: Navegar a WebView"""
        try:
            web_settings_button = self.driver.find_element(AppiumBy.ID, "com.example.app:id/web_settings")
            web_settings_button.click()
            
            # Esperar y cambiar a WebView
            webview_context = self.hybrid_handler.wait_for_webview(10)
            return self.hybrid_handler.switch_to_webview(webview_context)
        except:
            return False
    
    def _step_fill_web_form(self):
        """Paso: Llenar formulario en WebView"""
        try:
            # Llenar configuraciones web
            preference_input = self.wait.until(
                EC.presence_of_element_located((By.ID, "user_preference"))
            )
            preference_input.clear()
            preference_input.send_keys("Dark Mode")
            
            save_button = self.driver.find_element(By.ID, "save_preferences")
            save_button.click()
            
            # Esperar confirmación
            time.sleep(2)
            return True
        except:
            return False
    
    def _step_return_to_native(self):
        """Paso: Regresar a contexto nativo"""
        try:
            # Buscar botón de regreso en WebView
            back_button = self.driver.find_element(By.ID, "back_to_app")
            back_button.click()
            
            return self.hybrid_handler.switch_to_native()
        except:
            return False
    
    def _step_verify_changes(self):
        """Paso: Verificar cambios en la app nativa"""
        try:
            # Verificar que las configuraciones se aplicaron
            theme_indicator = self.wait.until(
                EC.presence_of_element_located((AppiumBy.ID, "com.example.app:id/theme_indicator"))
            )
            
            return "dark" in theme_indicator.text.lower()
        except:
            return False
    
    def debug_contexts(self):
        """Función de debugging para contextos"""
        print("🔍 Debug de contextos:")
        self.hybrid_handler._update_contexts()
        
        for context in self.hybrid_handler.available_contexts:
            print(f"  📱 {context}")
            
            try:
                self.driver.switch_to.context(context)
                
                if "NATIVE" in context:
                    # Intentar obtener información nativa
                    try:
                        activity = self.driver.current_activity
                        print(f"    📍 Activity: {activity}")
                    except:
                        print("    ⚠️ No se pudo obtener activity")
                
                elif "WEBVIEW" in context:
                    # Intentar obtener información web
                    try:
                        url = self.driver.current_url
                        title = self.driver.title
                        print(f"    🌐 URL: {url}")
                        print(f"    📄 Title: {title}")
                    except:
                        print("    ⚠️ No se pudo obtener info web")
                        
            except Exception as e:
                print(f"    ❌ Error cambiando a {context}: {str(e)}")


# Ejemplo de uso completo
def demo_hybrid_app_testing():
    """Demostración completa de testing híbrido"""
    
    # Configuración para app híbrida
    desired_caps = {
        "platformName": "Android",
        "platformVersion": "11", 
        "deviceName": "Android Emulator",
        "automationName": "UiAutomator2",
        "appPackage": "com.example.hybridapp",
        "appActivity": "com.example.hybridapp.MainActivity",
        
        # Configuraciones específicas para WebView
        "autoWebview": True,
        "nativeWebScreenshot": True,
        "recreateChromeDriverSessions": True,
        
        # Chrome driver configuration
        "chromedriverExecutable": "/path/to/chromedriver",
        "chromeOptions": {
            "w3c": False
        }
    }
    
    driver = webdriver.Remote("http://localhost:4723", desired_caps)
    
    try:
        tester = HybridAppTester(driver)
        
        print("🎯 Iniciando tests de aplicación híbrida")
        print("=" * 50)
        
        # Debug inicial de contextos
        tester.debug_contexts()
        print()
        
        # Ejecutar tests
        tests = [
            tester.test_native_to_webview_navigation,
            tester.test_webview_interactions,
            tester.test_webview_to_native_navigation,
            tester.test_mixed_context_workflow
        ]
        
        passed_tests = 0
        
        for test in tests:
            print(f"\n{'='*30}")
            if test():
                passed_tests += 1
            print(f"{'='*30}")
        
        print(f"\n📊 Resultados: {passed_tests}/{len(tests)} tests pasaron")
        
        if passed_tests == len(tests):
            print("🎉 ¡Todos los tests híbridos pasaron!")
        else:
            print("⚠️ Algunos tests fallaron, revisar implementación")
    
    except Exception as e:
        print(f"❌ Error general en testing híbrido: {str(e)}")
    
    finally:
        driver.quit()


if __name__ == "__main__":
    demo_hybrid_app_testing()