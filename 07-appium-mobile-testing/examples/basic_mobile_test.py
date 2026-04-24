"""
Ejemplo básico de test móvil con Appium
Demuestra configuración básica y test simple
"""

import pytest
from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Estos ejemplos requieren un servidor Appium y un emulador/dispositivo
# Android conectados; se omiten en CI y en cualquier entorno sin Appium.
pytestmark = pytest.mark.skip(
    reason="Ejemplo pedagógico: requiere servidor Appium + emulador Android"
)


class TestBasicMobileApp:
    """Test básico para aplicación móvil"""

    @pytest.fixture(scope="function")
    def android_driver(self):
        """Driver para Android"""
        desired_caps = {
            "platformName": "Android",
            "platformVersion": "11",
            "deviceName": "Android Emulator",
            "automationName": "UiAutomator2",
            "appPackage": "com.android.calculator2",
            "appActivity": "com.android.calculator2.Calculator",
            "noReset": True,
        }

        driver = webdriver.Remote("http://localhost:4723", desired_caps)
        driver.implicitly_wait(10)
        yield driver
        driver.quit()

    def test_calculator_basic_operation(self, android_driver):
        """Test básico de calculadora"""
        driver = android_driver

        # Encontrar elementos usando diferentes estrategias
        button_2 = driver.find_element(
            AppiumBy.ID, "com.android.calculator2:id/digit_2"
        )
        button_plus = driver.find_element(
            AppiumBy.ID, "com.android.calculator2:id/op_add"
        )
        button_3 = driver.find_element(
            AppiumBy.ID, "com.android.calculator2:id/digit_3"
        )
        button_equals = driver.find_element(
            AppiumBy.ID, "com.android.calculator2:id/eq"
        )

        # Realizar operación 2 + 3 = 5
        button_2.click()
        button_plus.click()
        button_3.click()
        button_equals.click()

        # Verificar resultado
        result = driver.find_element(AppiumBy.ID, "com.android.calculator2:id/result")
        assert result.text == "5"

    def test_using_accessibility_id(self, android_driver):
        """Test usando Accessibility ID"""
        driver = android_driver

        # Ejemplo de localizador por accessibility ID
        try:
            element = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "clear")
            element.click()
            print("✅ Element found by accessibility ID")
        except Exception:
            print("⚠️ Accessibility ID not available")

    def test_using_xpath(self, android_driver):
        """Test usando XPath (menos eficiente)"""
        driver = android_driver

        # XPath para encontrar botón por texto
        button_clear = driver.find_element(
            AppiumBy.XPATH, "//android.widget.Button[@text='CLR']"
        )

        button_clear.click()
        print("✅ Element found by XPath")

    def test_wait_strategies(self, android_driver):
        """Test de estrategias de espera"""
        driver = android_driver
        wait = WebDriverWait(driver, 10)

        # Wait explicit para elemento clickeable
        button = wait.until(
            EC.element_to_be_clickable(
                (AppiumBy.ID, "com.android.calculator2:id/digit_1")
            )
        )
        button.click()

        # Wait para presencia de elemento
        result = wait.until(
            EC.presence_of_element_located(
                (AppiumBy.ID, "com.android.calculator2:id/result")
            )
        )

        assert result.is_displayed()
        print("✅ Wait strategies working correctly")


if __name__ == "__main__":
    # Ejecutar tests si se ejecuta directamente
    pytest.main([__file__, "-v"])
