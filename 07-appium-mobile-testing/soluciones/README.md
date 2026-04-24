# Soluciones del Módulo 07: Appium + Mobile Testing

📄 **Test de referencia ejecutable con pytest**:
[`test_appium_solucion.py`](test_appium_solucion.py) — 3 tests básicos
(app abierta, elemento raíz, screenshot) con fixture que hace
``pytest.skip`` si Appium no está disponible.

## 🎯 Checklist de preparación

- [ ] Node.js ≥ 18 instalado (`node -v`)
- [ ] `npm install -g appium` (Appium 2.x)
- [ ] `appium driver install uiautomator2` (Android)
- [ ] `appium driver install xcuitest` (iOS, solo macOS)
- [ ] `adb devices` lista el dispositivo/emulador
- [ ] `appium-doctor` (legacy) o `appium --help` sin errores

## 🚀 Ciclo básico

```bash
# Terminal 1
appium                                # arranca server en :4723

# Terminal 2
pytest tests/
```

## 📄 `conftest.py` — fixture del driver

```python
import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options


@pytest.fixture(scope="function")
def driver():
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.device_name = "emulator-5554"
    options.app_package = "com.example.app"
    options.app_activity = "com.example.app.MainActivity"
    options.automation_name = "UiAutomator2"
    options.no_reset = True            # mantener datos entre tests
    # options.app = "/ruta/app.apk"    # para instalar al inicio

    drv = webdriver.Remote("http://127.0.0.1:4723", options=options)
    drv.implicitly_wait(5)             # espera base
    yield drv
    drv.quit()
```

## 🎭 Page Object Pattern

```python
# pages/base_page.py
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver, timeout: int = 10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def _find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def _click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()


# pages/login_page.py
class LoginPage(BasePage):
    USER  = (AppiumBy.ID, "com.example:id/username")
    PASS  = (AppiumBy.ID, "com.example:id/password")
    LOGIN = (AppiumBy.ID, "com.example:id/btn_login")

    def login(self, usuario: str, password: str):
        self._find(self.USER).send_keys(usuario)
        self._find(self.PASS).send_keys(password)
        self._click(self.LOGIN)
```

## 🧪 Test usando page objects

```python
def test_login_exitoso(driver):
    login = LoginPage(driver)
    login.login("demo", "s3cret")

    home = HomePage(driver)
    assert home.usuario_logueado() == "demo"
```

## 📍 Estrategias de localización

| Locator            | Cuándo usar                                    |
| ------------------ | ---------------------------------------------- |
| `AppiumBy.ID`      | Siempre que exista `resource-id`. Más estable. |
| `AppiumBy.ACCESSIBILITY_ID` | Etiquetas de accesibilidad. Idiomática. |
| `AppiumBy.XPATH`   | Último recurso. Frágil y lento.                |
| `AppiumBy.ANDROID_UIAUTOMATOR` | `new UiSelector().text("OK")`       |

## 🤏 Gestos (Appium 2.x con W3C Actions)

```python
from selenium.webdriver.common.actions.pointer_input import PointerInput
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from selenium.webdriver.common.actions import interaction


def swipe(driver, x1, y1, x2, y2, duracion_ms=500):
    finger = PointerInput(interaction.POINTER_TOUCH, "finger")
    actions = ActionBuilder(driver, mouse=finger)
    actions.pointer_action.move_to_location(x1, y1)
    actions.pointer_action.pointer_down()
    actions.pointer_action.pause(duracion_ms / 1000)
    actions.pointer_action.move_to_location(x2, y2)
    actions.pointer_action.release()
    actions.perform()
```

## 🐛 Errores comunes

1. **`Could not find a connected Android device`** → `adb devices`
   vacío. Inicia el emulador (Android Studio → AVD Manager) o conecta
   un dispositivo con depuración USB.
2. **`SessionNotCreatedException`** → capabilities mal pateadas.
   Revisa `platformName`, `deviceName`, paquete/activity del `.apk`.
3. **Tests flaky** → abusas de `implicitly_wait`. Usa
   `WebDriverWait` + `expected_conditions` explícitos.
4. **`time.sleep(n)`** → prohibido. Siempre espera por el estado, no
   por tiempo.

## 📚 Para profundizar

- <https://appium.io/docs/en/latest/>
- Appium Inspector (GUI) para encontrar selectores sin adivinar
- <https://github.com/appium/appium/tree/master/packages/appium>
