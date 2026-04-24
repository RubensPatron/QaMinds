# 📱 Módulo 7: Appium - Mobile Testing Automation ✅ COMPLETADO

> **Estado**: ✅ **MÓDULO COMPLETADO** - Testing móvil con Android e iOS implementado.
> **Progreso del Curso**: 7/8 módulos principales | 🎯 Automatización móvil profesional

## 📖 Objetivos

Al completar este módulo, podrás:

- ✅ Configurar entornos de testing móvil con Appium
- ✅ Automatizar pruebas en aplicaciones Android e iOS
- ✅ Implementar localizadores móviles efectivos
- ✅ Simular gestos táctiles complejos
- ✅ Aplicar Page Object Model para móviles
- ✅ Manejar contextos nativos y web
- ✅ Ejecutar pruebas en múltiples dispositivos
- ✅ Integrar con frameworks de testing
- ✅ Optimizar performance y paralelización
- ✅ Diagnosticar y resolver problemas comunes

## Contenido

Este módulo cubre los siguientes temas:

- Fundamentos de Appium y arquitectura cliente-servidor
- Configuración de Android SDK y Appium Server
- Tipos de aplicaciones móviles (nativas, híbridas, web)
- Estrategias de localización de elementos
- Gestos táctiles y interacciones avanzadas
- Page Object Pattern para testing móvil
- Manejo de contextos y WebViews
- Testing multiplataforma (Android/iOS)
- Integración con pytest y frameworks
- Paralelización y testing distribuido

## Ejercicios

El módulo incluye 8 ejercicios prácticos progresivos:

1. **Configuración y Setup** - Entorno de desarrollo
2. **Localizadores Móviles** - Estrategias de localización
3. **Gestos Táctiles** - Tap, swipe, scroll, pinch
4. **Page Object Model** - Arquitectura escalable
5. **Contextos y WebViews** - Testing híbrido
6. **Testing Multiplataforma** - Android e iOS
7. **Integración con Pytest** - Framework profesional
8. **Paralelización Avanzada** - Testing distribuido

## Ejemplos

Se incluyen ejemplos completos de testing:

- `basic-mobile-test.py` - Test básico de aplicación nativa
- `gestures-demo.py` - Demostración de gestos táctiles
- `page-object-example.py` - Implementación de POM
- `hybrid-app-test.py` - Testing de aplicación híbrida

## 🏗️ Arquitectura de Appium

### Componentes Principales

```text
📱 Mobile App ←→ 🤖 Appium Server ←→ 🐍 Test Script
      ↓                 ↓                   ↓
  Target App      WebDriver Hub      Python Client
  (Android/iOS)   (Automation)       (Test Logic)
```

- **📱 Mobile App**: Aplicación objetivo (nativa, híbrida, web)
- **🤖 Appium Server**: Servidor de automatización WebDriver
- **🐍 Test Script**: Scripts de prueba en Python
- **📋 Desired Capabilities**: Configuración del dispositivo y app
- **🎯 Locators**: Estrategias para encontrar elementos UI

## 📋 Configuración Requerida

### Android Development

```bash
# Android SDK
export ANDROID_HOME=/path/to/android-sdk
export PATH=$PATH:$ANDROID_HOME/tools:$ANDROID_HOME/platform-tools

# Verificar instalación
adb devices
```

### Appium Server

```bash
# Instalación global
npm install -g appium

# Drivers específicos
appium driver install uiautomator2  # Android
appium driver install xcuitest     # iOS

# Iniciar servidor
appium server --port 4723
```

### Python Dependencies

```python
# requirements.txt
appium-python-client==2.11.1
selenium==4.15.0
pytest==7.4.0
pytest-xdist==3.3.1
pytest-html==4.0.2
pillow==10.0.0
```

## 🎯 Desired Capabilities

### Android Configuration

```python
android_caps = {
    "platformName": "Android",
    "platformVersion": "11",
    "deviceName": "Android Emulator",
    "automationName": "UiAutomator2",
    "app": "/path/to/app.apk",
    "appActivity": "com.example.MainActivity",
    "appPackage": "com.example.app",
    "noReset": False,
    "fullReset": False
}
```

### iOS Configuration

```python
ios_caps = {
    "platformName": "iOS",
    "platformVersion": "15.0",
    "deviceName": "iPhone 13",
    "automationName": "XCUITest",
    "app": "/path/to/app.ipa",
    "bundleId": "com.example.app",
    "noReset": False,
    "fullReset": False
}
```

## 🔍 Estrategias de Localización

### Localizadores Nativos

```python
# ID (más confiable)
driver.find_element(AppiumBy.ID, "com.example:id/button")

# Accessibility ID (multiplataforma)
driver.find_element(AppiumBy.ACCESSIBILITY_ID, "login-button")

# XPath (flexible pero lento)
driver.find_element(AppiumBy.XPATH, "//android.widget.Button[@text='Login']")

# Class Name
driver.find_element(AppiumBy.CLASS_NAME, "android.widget.EditText")

# Android UiSelector
driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,
    'new UiSelector().text("Login")')
```

### Localizadores iOS

```python
# iOS Predicate String
driver.find_element(AppiumBy.IOS_PREDICATE,
    'name == "login-button" AND visible == 1')

# iOS Class Chain
driver.find_element(AppiumBy.IOS_CLASS_CHAIN,
    '**/XCUIElementTypeButton[`name == "Login"`]')
```

## ✋ Gestos Táctiles

### Gestos Básicos

```python
from appium.webdriver.common.appiumby import AppiumBy
from appium.webdriver.common.touch_action import TouchAction

# Tap
TouchAction(driver).tap(element).perform()

# Long Press
TouchAction(driver).long_press(element).perform()

# Swipe
driver.swipe(start_x, start_y, end_x, end_y, duration=1000)
```

### Gestos Avanzados

```python
from selenium.webdriver.common.actions import interaction
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from selenium.webdriver.common.actions.pointer_input import PointerInput

# Multi-touch (Pinch/Zoom)
def pinch_zoom(driver, element, scale=2):
    action = ActionBuilder(driver)
    pointer1 = PointerInput(interaction.POINTER_TOUCH, "finger1")
    pointer2 = PointerInput(interaction.POINTER_TOUCH, "finger2")

    # Implementar lógica de pinch/zoom
    action.add_pointer_input(pointer1).add_pointer_input(pointer2)
    action.perform()
```

## 🏗️ Page Object Model

### Base Page Class

```python
from appium.webdriver.webdriver import WebDriver
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def tap(self, locator):
        element = self.find_element(locator)
        element.click()

    def send_keys(self, locator, text):
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)
```

### Specific Page Implementation

```python
class LoginPage(BasePage):
    # Locators
    USERNAME_FIELD = (AppiumBy.ID, "com.example:id/username")
    PASSWORD_FIELD = (AppiumBy.ID, "com.example:id/password")
    LOGIN_BUTTON = (AppiumBy.ID, "com.example:id/login")

    def login(self, username, password):
        self.send_keys(self.USERNAME_FIELD, username)
        self.send_keys(self.PASSWORD_FIELD, password)
        self.tap(self.LOGIN_BUTTON)
```

## 🔄 Contextos y WebViews

### Manejo de Contextos

```python
# Listar contextos disponibles
contexts = driver.contexts
print(f"Available contexts: {contexts}")

# Cambiar a contexto nativo
driver.switch_to.context("NATIVE_APP")

# Cambiar a contexto web
driver.switch_to.context("WEBVIEW_com.example.app")

# Verificar contexto actual
current_context = driver.current_context
print(f"Current context: {current_context}")
```

### Testing Híbrido

```python
class HybridAppTest:
    def test_native_to_webview(self):
        # Iniciar en contexto nativo
        driver.switch_to.context("NATIVE_APP")

        # Interactuar con elementos nativos
        native_button = driver.find_element(AppiumBy.ID, "webview-button")
        native_button.click()

        # Cambiar a WebView
        driver.switch_to.context("WEBVIEW_com.example.app")

        # Interactuar con elementos web
        web_element = driver.find_element(By.CSS_SELECTOR, "#submit-btn")
        web_element.click()
```

## 🎮 Testing de Aplicaciones

### Aplicación Nativa

```python
import pytest
from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy

class TestNativeApp:

    @pytest.fixture(scope="function")
    def driver(self):
        caps = {
            "platformName": "Android",
            "platformVersion": "11",
            "deviceName": "Android Emulator",
            "automationName": "UiAutomator2",
            "app": "/path/to/native-app.apk"
        }

        driver = webdriver.Remote("http://localhost:4723", caps)
        yield driver
        driver.quit()

    def test_login_flow(self, driver):
        # Test de flujo de login
        username = driver.find_element(AppiumBy.ID, "username")
        password = driver.find_element(AppiumBy.ID, "password")
        login_btn = driver.find_element(AppiumBy.ID, "login")

        username.send_keys("testuser")
        password.send_keys("password123")
        login_btn.click()

        # Verificar navegación exitosa
        welcome = driver.find_element(AppiumBy.ID, "welcome-message")
        assert welcome.is_displayed()
```

### Aplicación Web Móvil

```python
class TestMobileWeb:

    @pytest.fixture(scope="function")  
    def driver(self):
        caps = {
            "platformName": "Android",
            "platformVersion": "11",
            "deviceName": "Android Emulator",
            "automationName": "UiAutomator2",
            "browserName": "Chrome",
            "chromedriverExecutable": "/path/to/chromedriver"
        }

        driver = webdriver.Remote("http://localhost:4723", caps)
        yield driver
        driver.quit()

    def test_mobile_website(self, driver):
        driver.get("https://example.com")

        # Testing responsive
        title = driver.find_element(By.TAG_NAME, "h1")
        assert title.is_displayed()
```

## 🔧 Integración con Pytest

### Configuración de Testing

```python
# conftest.py
import pytest
from appium import webdriver

def pytest_addoption(parser):
    parser.addoption("--platform", action="store", default="android")
    parser.addoption("--device", action="store", default="emulator")

@pytest.fixture(scope="session")
def platform(request):
    return request.config.getoption("--platform")

@pytest.fixture(scope="function")
def mobile_driver(platform):
    if platform.lower() == "android":
        caps = {
            "platformName": "Android",
            "platformVersion": "11",
            "deviceName": "Android Emulator",
            "automationName": "UiAutomator2"
        }
    else:  # iOS
        caps = {
            "platformName": "iOS",
            "platformVersion": "15.0",
            "deviceName": "iPhone 13",
            "automationName": "XCUITest"
        }

    driver = webdriver.Remote("http://localhost:4723", caps)
    yield driver
    driver.quit()
```

### Ejecución de Tests

```bash
# Test en Android
pytest tests/ --platform=android

# Test en iOS  
pytest tests/ --platform=ios

# Tests en paralelo
pytest tests/ -n 3

# Generar reporte HTML
pytest tests/ --html=report.html
```

## 📊 Testing Paralelo

### Configuración Multi-Dispositivo

```python
# parallel_config.py
ANDROID_DEVICES = [
    {
        "platformName": "Android",
        "platformVersion": "11",
        "deviceName": "emulator-5554",
        "systemPort": 8200
    },
    {
        "platformName": "Android",
        "platformVersion": "12",
        "deviceName": "emulator-5556",
        "systemPort": 8201
    }
]

IOS_DEVICES = [
    {
        "platformName": "iOS",
        "platformVersion": "15.0",
        "deviceName": "iPhone 13",
        "wdaLocalPort": 8100
    },
    {
        "platformName": "iOS",
        "platformVersion": "16.0",
        "deviceName": "iPhone 14",
        "wdaLocalPort": 8101
    }
]
```

### Implementación Paralela

```python
import threading
from concurrent.futures import ThreadPoolExecutor
from appium import webdriver

class ParallelTesting:

    def run_test_on_device(self, caps, test_func):
        driver = webdriver.Remote("http://localhost:4723", caps)
        try:
            result = test_func(driver)
            return result
        finally:
            driver.quit()

    def run_parallel_tests(self, devices, test_func):
        with ThreadPoolExecutor(max_workers=len(devices)) as executor:
            futures = [
                executor.submit(self.run_test_on_device, caps, test_func)
                for caps in devices
            ]

            results = [future.result() for future in futures]
            return results
```

## 🐛 Troubleshooting Común

### Problemas de Conexión

```python
# Verificar estado de Appium Server
def check_appium_server():
    try:
        response = requests.get("http://localhost:4723/status")
        return response.status_code == 200
    except:
        return False

# Reiniciar ADB
def restart_adb():
    os.system("adb kill-server")
    os.system("adb start-server")
```

### Manejo de Errores

```python
from selenium.common.exceptions import *
from appium.common.exceptions import *

def robust_find_element(driver, locator, timeout=10):
    try:
        wait = WebDriverWait(driver, timeout)
        return wait.until(EC.presence_of_element_located(locator))
    except TimeoutException:
        print(f"Element not found: {locator}")
        return None
    except WebDriverException as e:
        print(f"WebDriver error: {e}")
        return None
```

## 📈 Mejores Prácticas

### Performance Optimization

```python
# Usar implicit waits conservadoramente
driver.implicitly_wait(5)

# Preferred: explicit waits
wait = WebDriverWait(driver, 10)
element = wait.until(EC.element_to_be_clickable(locator))

# Evitar sleeps
time.sleep(3)  # ❌ No hacer esto

# Usar expected conditions
wait.until(EC.invisibility_of_element(loading_locator))  # ✅ Mejor
```

### Configuración Robusta

```python
# Retry mechanism
def retry_action(action, max_attempts=3):
    for attempt in range(max_attempts):
        try:
            return action()
        except Exception as e:
            if attempt == max_attempts - 1:
                raise e
            time.sleep(1)

# Cleanup automático
@pytest.fixture
def driver():
    driver = create_driver()
    yield driver
    cleanup_driver(driver)
```

## 🚀 Próximos Pasos

Una vez completado este módulo, estarás preparado para:

- 📱 Automatizar testing móvil en entornos profesionales
- 🔧 Configurar pipelines de CI/CD para mobile testing
- 📊 Implementar estrategias de testing multiplataforma
- 🎯 Optimizar performance y escalabilidad
- 🏗️ Diseñar arquitecturas de testing robustas

## 📚 Recursos Adicionales

- [Appium Documentation](http://appium.io/docs/)
- [Android Testing Guide](https://developer.android.com/training/testing)
- [iOS Testing Resources](https://developer.apple.com/documentation/xctest)
- [Selenium WebDriver](https://selenium-python.readthedocs.io/)

---

**¡Comienza tu viaje en Mobile Testing Automation con Appium!** 📱🚀

## 📖 Objetivos

- Configurar Appium para automatización móvil
- Escribir tests automatizados para aplicaciones Android
- Integrar Appium con Behave para BDD móvil
- Configurar dispositivos virtuales y reales
- Implementar patrones avanzados de testing móvil

## 🎯 ¿Qué es Appium

**Appium** es una herramienta de automatización móvil que permite:

- 📱 Testing **multiplataforma** (Android, iOS)
- 🔍 **Localizar elementos** en aplicaciones móviles
- 🤖 **Automatizar interacciones** de usuario
- 🧪 **Integración** con frameworks de testing

### Arquitectura de Appium

```text
Test Script (Python) ↔ Appium Server ↔ Mobile Device/Emulator
                                     ↔ Android Driver (UIAutomator2)
                                     ↔ iOS Driver (XCUITest)
```

## 🛠️ Instalación y Configuración

### Prerrequisitos

#### Para Android

- ✅ **Android Studio** instalado
- ✅ **Android SDK** configurado
- ✅ **Java JDK** 8 o superior
- ✅ **Variables de entorno** configuradas

#### Variables de Entorno (Windows)

```bash
ANDROID_HOME=C:\\Users\\YourUser\\AppData\\Local\\Android\\Sdk
JAVA_HOME=C:\\Program Files\\Java\\jdk-11.0.x
PATH=%PATH%;%ANDROID_HOME%\\platform-tools;%ANDROID_HOME%\\tools;%JAVA_HOME%\\bin
```

### Instalación de Appium

```bash
# Instalar Node.js (requerido para Appium)
# Descargar desde: https://nodejs.org/

# Instalar Appium globalmente
npm install -g appium

# Instalar drivers necesarios
appium driver install uiautomator2
appium driver install xcuitest  # Para iOS

# Verificar instalación
appium doctor --android
```

### Instalación de Cliente Python

✅ **Si ejecutaste `python scripts/setup_inicial.py`, Appium Python ya está instalado!**

**Para verificar tu configuración:**

```bash
# Verificar ambiente virtual activo
source venv/bin/activate  # Windows: venv\Scripts\activate

# Verificar instalación de Appium Python
python -c "import appium; print('✅ Appium Python instalado')"
```

## 📋 Configuración Básica

### Desired Capabilities

```python
from appium import webdriver

# Configuración para Android
desired_caps = {
    'platformName': 'Android',
    'platformVersion': '11.0',
    'deviceName': 'Android Emulator',
    'app': '/path/to/your/app.apk',
    'automationName': 'UiAutomator2',
    'appPackage': 'com.example.myapp',
    'appActivity': 'com.example.myapp.MainActivity'
}

# Conectar al servidor Appium
driver = webdriver.Remote('http://localhost:4723/wd/hub', desired_caps)
```

### Ejemplo Básico de Test

```python
import time
from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy

class TestMobileApp:
    def setup_method(self):
        """Configuración antes de cada test"""
        desired_caps = {
            'platformName': 'Android',
            'deviceName': 'emulator-5554',
            'appPackage': 'com.android.calculator2',
            'appActivity': 'com.android.calculator2.Calculator'
        }

        self.driver = webdriver.Remote(
            'http://localhost:4723/wd/hub',
            desired_caps
        )

    def test_calculator_sum(self):
        """Test básico de suma en calculadora"""
        # Encontrar elementos por ID
        self.driver.find_element(AppiumBy.ID, "com.android.calculator2:id/digit_5").click()
        self.driver.find_element(AppiumBy.ID, "com.android.calculator2:id/op_add").click()
        self.driver.find_element(AppiumBy.ID, "com.android.calculator2:id/digit_3").click()
        self.driver.find_element(AppiumBy.ID, "com.android.calculator2:id/eq").click()

        # Verificar resultado
        result = self.driver.find_element(AppiumBy.ID, "com.android.calculator2:id/result")
        assert result.text == "8"

    def teardown_method(self):
        """Limpieza después de cada test"""
        self.driver.quit()
```

## 🔍 Estrategias de Localización

### Por ID (Recomendado)

```python
element = driver.find_element(AppiumBy.ID, "com.example:id/button")
```

### Por XPath

```python
element = driver.find_element(AppiumBy.XPATH, "//android.widget.Button[@text='Login']")
```

### Por Accessibility ID

```python
element = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "login-button")
```

### Por Texto

```python
element = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR,
                             'new UiSelector().text("Login")')
```

## 🎭 Interacciones Comunes

### Gestos Básicos

```python
# Click
element.click()

# Escribir texto
element.send_keys("texto")

# Limpiar texto
element.clear()

# Swipe
driver.swipe(start_x, start_y, end_x, end_y, duration)

# Scroll
driver.scroll(element1, element2)

# Tap en coordenadas
driver.tap([(x, y)], duration)
```

### Gestos Avanzados

```python
from selenium.webdriver.common.actions import interaction
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from selenium.webdriver.common.actions.pointer_input import PointerInput

# Tap and hold
actions = ActionBuilder(driver)
pointer = PointerInput(interaction.POINTER_TOUCH, "finger")
actions.add_action(pointer.move_to_location(x, y))
actions.add_action(pointer.pointer_down())
actions.add_action(pointer.pause(2))  # Hold for 2 seconds
actions.add_action(pointer.pointer_up())
actions.perform()
```

## 🥒 Integración con Behave

### Feature para Testing Móvil

```gherkin
Feature: Login móvil
  Como usuario móvil
  Quiero poder iniciar sesión
  Para acceder a la aplicación

  Background:
    Given que la aplicación está iniciada
    And que estoy en la pantalla de login

  @mobile @login
  Scenario: Login exitoso
    When ingreso el email "user@test.com"
    And ingreso la contraseña "password123"
    And toco el botón "Iniciar Sesión"
    Then debería ver la pantalla principal
    And debería ver el mensaje "Bienvenido"

  @mobile @gestures
  Scenario: Navegación con gestos
    Given que estoy en la pantalla principal
    When deslizo hacia la izquierda
    Then debería ver el menú lateral
```

### Step Definitions Móviles

```python
from behave import given, when, then
from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy

@given('que la aplicación está iniciada')
def step_app_iniciada(context):
    desired_caps = {
        'platformName': 'Android',
        'deviceName': 'emulator-5554',
        'appPackage': 'com.example.myapp',
        'appActivity': 'com.example.myapp.MainActivity'
    }

    context.driver = webdriver.Remote(
        'http://localhost:4723/wd/hub',
        desired_caps
    )

@when('ingreso el email "{email}"')
def step_ingreso_email(context, email):
    email_field = context.driver.find_element(AppiumBy.ID, "email_input")
    email_field.clear()
    email_field.send_keys(email)

@when('toco el botón "{button_text}"')
def step_toco_boton(context, button_text):
    button = context.driver.find_element(
        AppiumBy.ANDROID_UIAUTOMATOR,
        f'new UiSelector().text("{button_text}")'
    )
    button.click()
```

## 🏗️ Page Object Pattern para Móvil

```python
class LoginPage:
    def __init__(self, driver):
        self.driver = driver

    # Localizadores
    EMAIL_INPUT = (AppiumBy.ID, "com.example:id/email")
    PASSWORD_INPUT = (AppiumBy.ID, "com.example:id/password")
    LOGIN_BUTTON = (AppiumBy.ID, "com.example:id/login_btn")
    ERROR_MESSAGE = (AppiumBy.ID, "com.example:id/error_text")

    # Acciones
    def enter_email(self, email):
        self.driver.find_element(*self.EMAIL_INPUT).send_keys(email)

    def enter_password(self, password):
        self.driver.find_element(*self.PASSWORD_INPUT).send_keys(password)

    def tap_login(self):
        self.driver.find_element(*self.LOGIN_BUTTON).click()

    def get_error_message(self):
        return self.driver.find_element(*self.ERROR_MESSAGE).text

    def login(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.tap_login()
```

## 🔧 Configuración Avanzada

### Manejo de Múltiples Dispositivos

```python
# Configuración para diferentes dispositivos
DEVICE_CONFIGS = {
    'android_phone': {
        'platformName': 'Android',
        'deviceName': 'Pixel_4_API_30',
        'udid': 'emulator-5554'
    },
    'android_tablet': {
        'platformName': 'Android',
        'deviceName': 'Nexus_10_API_30',
        'udid': 'emulator-5556'
    }
}

# Ejecutar en paralelo
from concurrent.futures import ThreadPoolExecutor

def run_test_on_device(device_config):
    driver = webdriver.Remote('http://localhost:4723/wd/hub', device_config)
    # ... ejecutar tests
    driver.quit()

with ThreadPoolExecutor(max_workers=2) as executor:
    executor.map(run_test_on_device, DEVICE_CONFIGS.values())
```

## 📊 Reportes y CI/CD

### Captura de Screenshots

```python
def capture_screenshot_on_failure(context, scenario):
    """Capturar screenshot si el test falla"""
    if scenario.status == "failed" and hasattr(context, 'driver'):
        screenshot_name = f"failure_{scenario.name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        context.driver.save_screenshot(f"screenshots/{screenshot_name}")
```

### Integración GitLab CI

```yaml
mobile_tests:
  image: appium/appium:latest
  services:
    - android-emulator
  script:
    - pip install -r requirements.txt
    - appium &
    - adb wait-for-device
    - behave features/mobile/ -f json -o mobile_results.json
  artifacts:
    reports:
      junit: mobile_results.xml
    paths:
      - screenshots/
```

## ⚠️ Buenas Prácticas

### ✅ DO

- **Usa IDs únicos** para elementos cuando sea posible
- **Implementa waits explícitos** para elementos
- **Organiza con Page Objects** para mantenibilidad
- **Captura screenshots** en fallos
- **Usa diferentes dispositivos** para testing

### ❌ DON'T

- No uses **sleeps fijos** - usa waits inteligentes
- No hagas **tests demasiado largos**
- No ignores la **gestión de sesión** de Appium
- No olvides **cerrar drivers** apropiadamente

## 🎯 Ejercicios Prácticos

1. **Calculator Testing**: Automatizar calculadora Android
2. **Form Testing**: Testing de formularios complejos
3. **Navigation Testing**: Testing de navegación y gestos
4. **API + Mobile**: Combinación de testing API y móvil

## ⏱️ Tiempo Estimado: 2-3 semanas

---

**Archivo siguiente**: `../08-android-studio-setup/README.md`

## 💡 Soluciones de referencia

Cuando hayas intentado resolver los ejercicios por tu cuenta (¡o te hayas
implementación de referencia con notas de diseño, errores comunes y
enlaces para profundizar.

> ⚠️ Evita leerlas antes de intentar. El aprendizaje real está en el proceso
> de equivocarse, no en copiar la respuesta correcta.
