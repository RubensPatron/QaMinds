"""
Environment Configuration for Behave BDD Tests
============================================

Configuración del entorno para tests BDD con Selenium y API testing.
"""

import os
import time
import signal
import subprocess
import sys
import atexit
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.common.exceptions import WebDriverException

# Configuración global
FLASK_APP_PORT = 5000
FLASK_APP_HOST = "127.0.0.1"
FLASK_APP_URL = f"http://{FLASK_APP_HOST}:{FLASK_APP_PORT}"

# Variable global para el proceso de Flask
flask_process = None

def get_chrome_options():
    """Configurar opciones de Chrome para testing"""
    chrome_options = Options()
    
    # Configuración para CI/CD y headless
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--disable-extensions")
    chrome_options.add_argument("--disable-web-security")
    chrome_options.add_argument("--allow-running-insecure-content")
    
    # Configuración de red
    chrome_options.add_argument("--remote-debugging-port=9222")
    
    # Configuración de logging
    chrome_options.add_argument("--log-level=3")  # Suprimir logs INFO
    chrome_options.add_experimental_option('excludeSwitches', ['enable-logging'])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    
    return chrome_options

def is_flask_running():
    """Verificar si Flask está ejecutándose"""
    try:
        response = requests.get(FLASK_APP_URL, timeout=2)
        return response.status_code == 200
    except requests.exceptions.RequestException:
        return False

def start_flask_app():
    """Iniciar la aplicación Flask para testing"""
    global flask_process
    
    # Verificar si ya está ejecutándose
    if is_flask_running():
        print(f"Flask app ya está ejecutándose en {FLASK_APP_URL}")
        return True
    
    try:
        # Cambiar al directorio del proyecto
        project_dir = os.path.join(os.path.dirname(__file__), '..')
        
        # Configuración del entorno
        env = os.environ.copy()
        env['FLASK_APP'] = 'app.py'
        env['FLASK_ENV'] = 'testing'
        env['PYTHONPATH'] = project_dir
        
        # Iniciar Flask
        print(f"Iniciando Flask app en {FLASK_APP_URL}...")
        flask_process = subprocess.Popen(
            [sys.executable, 'app.py'],
            cwd=project_dir,
            env=env,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            preexec_fn=None if os.name == 'nt' else os.setsid
        )
        
        # Esperar a que Flask se inicie
        max_attempts = 30
        for attempt in range(max_attempts):
            if is_flask_running():
                print(f"✓ Flask app iniciada correctamente en {FLASK_APP_URL}")
                return True
            time.sleep(1)
            
        # Si llegamos aquí, Flask no se inició
        print("✗ Flask app no se pudo iniciar")
        stop_flask_app()
        return False
        
    except Exception as e:
        print(f"Error iniciando Flask: {e}")
        return False

def stop_flask_app():
    """Detener la aplicación Flask"""
    global flask_process
    
    if flask_process:
        try:
            if os.name == 'nt':  # Windows
                flask_process.terminate()
            else:  # Unix/Linux
                os.killpg(os.getpgid(flask_process.pid), signal.SIGTERM)
            
            # Esperar a que termine
            flask_process.wait(timeout=5)
            print("✓ Flask app detenida correctamente")
            
        except subprocess.TimeoutExpired:
            # Forzar terminación si no responde
            if os.name == 'nt':
                flask_process.kill()
            else:
                os.killpg(os.getpgid(flask_process.pid), signal.SIGKILL)
            print("✓ Flask app terminada forzadamente")
            
        except Exception as e:
            print(f"Warning: Error deteniendo Flask: {e}")
        finally:
            flask_process = None

def setup_selenium_driver(context):
    """Configurar Selenium WebDriver"""
    try:
        chrome_options = get_chrome_options()
        
        # Intentar usar chromedriver del PATH
        context.driver = webdriver.Chrome(options=chrome_options)
        context.driver.implicitly_wait(10)
        
        # Configurar timeouts
        context.driver.set_page_load_timeout(30)
        context.driver.set_script_timeout(30)
        
        print("✓ Selenium WebDriver configurado")
        return True
        
    except WebDriverException as e:
        print(f"✗ Error configurando WebDriver: {e}")
        print("Asegúrate de tener Chrome y chromedriver instalados")
        return False
    except Exception as e:
        print(f"✗ Error inesperado con WebDriver: {e}")
        return False

def cleanup_selenium_driver(context):
    """Limpiar Selenium WebDriver"""
    if hasattr(context, 'driver') and context.driver:
        try:
            context.driver.quit()
            print("✓ Selenium WebDriver cerrado correctamente")
        except Exception as e:
            print(f"Warning: Error cerrando WebDriver: {e}")
        finally:
            context.driver = None

# Hooks de Behave

def before_all(context):
    """Configuración antes de ejecutar todos los tests"""
    print("=" * 60)
    print("INICIANDO SUITE DE TESTS BDD")
    print("=" * 60)
    
    # Configurar flags de contexto
    context.config.setup_logging = False  # Evitar logging verboso
    
    # Iniciar aplicación Flask
    if not start_flask_app():
        print("✗ No se pudo iniciar Flask. Algunos tests fallarán.")
        context.flask_available = False
    else:
        context.flask_available = True
    
    # Registrar limpieza al salir
    atexit.register(cleanup_all)

def before_scenario(context, scenario):
    """Configuración antes de cada escenario"""
    # Determinar qué tipo de test es
    context.is_web_test = 'web' in scenario.tags or 'selenium' in scenario.tags
    context.is_api_test = 'api' in scenario.tags or 'rest' in scenario.tags
    
    # Configurar Selenium solo para tests web
    if context.is_web_test:
        if not setup_selenium_driver(context):
            scenario.skip("Selenium WebDriver no disponible")
            return
    
    # Verificar Flask para tests API
    if context.is_api_test and not context.flask_available:
        scenario.skip("Flask app no disponible")
        return
    
    # Configurar sesión para tests API que lo requieran
    if context.is_api_test:
        import requests
        context.session = requests.Session()

def after_scenario(context, scenario):
    """Limpieza después de cada escenario"""
    # Limpiar Selenium
    if hasattr(context, 'driver'):
        cleanup_selenium_driver(context)
    
    # Limpiar sesión de requests
    if hasattr(context, 'session'):
        context.session.close()
    
    # Log del resultado
    if scenario.status == 'failed':
        print(f"✗ FAILED: {scenario.name}")
    else:
        print(f"✓ PASSED: {scenario.name}")

def after_all(context):
    """Limpieza después de todos los tests"""
    print("=" * 60)
    print("FINALIZANDO SUITE DE TESTS BDD")
    print("=" * 60)
    
    cleanup_all()

def cleanup_all():
    """Limpieza completa del entorno"""
    stop_flask_app()
    print("✓ Limpieza completa realizada")

# Manejo de errores y debugging

def before_step(context, step):
    """Antes de cada step (para debugging)"""
    # Uncomment para debugging detallado
    # print(f"Ejecutando: {step.keyword} {step.name}")
    pass

def after_step(context, step):
    """Después de cada step (para debugging y screenshots)"""
    if step.status == 'failed' and hasattr(context, 'driver') and context.driver:
        # Tomar screenshot en caso de error
        try:
            screenshot_dir = os.path.join(os.path.dirname(__file__), '..', 'screenshots')
            os.makedirs(screenshot_dir, exist_ok=True)
            
            screenshot_name = f"error_{step.name.replace(' ', '_')}.png"
            screenshot_path = os.path.join(screenshot_dir, screenshot_name)
            
            context.driver.save_screenshot(screenshot_path)
            print(f"Screenshot guardado: {screenshot_path}")
            
        except Exception as e:
            print(f"No se pudo tomar screenshot: {e}")

# Configuración especial para tags

def before_tag(context, tag):
    """Configuración especial basada en tags"""
    if tag == "slow":
        # Tests que pueden tomar más tiempo
        if hasattr(context, 'driver'):
            context.driver.implicitly_wait(20)
    
    elif tag == "integration":
        # Tests de integración - verificar que todo esté disponible
        if not context.flask_available:
            print("Saltando test de integración - Flask no disponible")
            context.scenario.skip("Flask app requerida para tests de integración")

def after_tag(context, tag):
    """Limpieza después de tags especiales"""
    if tag == "slow":
        # Restaurar timeouts normales
        if hasattr(context, 'driver'):
            context.driver.implicitly_wait(10)

# Utilidades para debugging

def print_page_source(context):
    """Imprimir HTML de la página actual (para debugging)"""
    if hasattr(context, 'driver') and context.driver:
        print("HTML de la página:")
        print(context.driver.page_source)

def print_response_details(context):
    """Imprimir detalles de la respuesta HTTP (para debugging)"""
    if hasattr(context, 'response'):
        print(f"Status Code: {context.response.status_code}")
        print(f"Headers: {dict(context.response.headers)}")
        print(f"Content: {context.response.text}")

# Configuración de logging personalizada
import logging

def setup_custom_logging():
    """Configurar logging personalizado para tests"""
    logging.basicConfig(
        level=logging.WARNING,  # Solo warnings y errores
        format='%(levelname)s: %(message)s'
    )
    
    # Silenciar logs verbosos de Selenium
    logging.getLogger('selenium').setLevel(logging.WARNING)
    logging.getLogger('urllib3').setLevel(logging.WARNING)

# Inicializar logging al importar
setup_custom_logging()