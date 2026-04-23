"""
Ejemplo de Page Object Model para aplicaciones móviles
Demuestra arquitectura escalable y mantenible
"""

from appium.webdriver.webdriver import WebDriver
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time


class BasePage:
    """Página base con funcionalidades comunes"""
    
    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    def find_element(self, locator, timeout=10):
        """Buscar elemento con wait explícito"""
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.presence_of_element_located(locator))
    
    def find_elements(self, locator, timeout=10):
        """Buscar múltiples elementos"""
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.presence_of_all_elements_located(locator))
    
    def click_element(self, locator, timeout=10):
        """Click en elemento con wait"""
        element = self.wait_for_clickable(locator, timeout)
        element.click()
    
    def send_keys_to_element(self, locator, text, timeout=10):
        """Escribir texto en elemento"""
        element = self.find_element(locator, timeout)
        element.clear()
        element.send_keys(text)
    
    def wait_for_clickable(self, locator, timeout=10):
        """Esperar a que elemento sea clickeable"""
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.element_to_be_clickable(locator))
    
    def wait_for_visible(self, locator, timeout=10):
        """Esperar a que elemento sea visible"""
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.visibility_of_element_located(locator))
    
    def wait_for_invisible(self, locator, timeout=10):
        """Esperar a que elemento sea invisible"""
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.invisibility_of_element_located(locator))
    
    def is_element_present(self, locator, timeout=5):
        """Verificar si elemento está presente"""
        try:
            self.find_element(locator, timeout)
            return True
        except TimeoutException:
            return False
    
    def get_text(self, locator, timeout=10):
        """Obtener texto de elemento"""
        element = self.find_element(locator, timeout)
        return element.text
    
    def scroll_to_element(self, element_text, max_scrolls=5):
        """Scroll hasta encontrar elemento por texto"""
        for i in range(max_scrolls):
            try:
                locator = (AppiumBy.XPATH, f"//*[@text='{element_text}']")
                return self.find_element(locator, timeout=2)
            except TimeoutException:
                self._scroll_up()
                time.sleep(1)
        
        raise Exception(f"Element with text '{element_text}' not found")
    
    def _scroll_up(self):
        """Scroll hacia arriba"""
        size = self.driver.get_window_size()
        start_x = size['width'] // 2
        start_y = size['height'] * 0.8
        end_x = size['width'] // 2
        end_y = size['height'] * 0.2
        
        self.driver.swipe(start_x, start_y, end_x, end_y, 800)
    
    def take_screenshot(self, name="screenshot"):
        """Tomar captura de pantalla"""
        filename = f"{name}_{int(time.time())}.png"
        self.driver.save_screenshot(filename)
        return filename


class LoginPage(BasePage):
    """Página de login con localizadores y métodos específicos"""
    
    # Localizadores
    USERNAME_INPUT = (AppiumBy.ID, "com.example.app:id/username")
    PASSWORD_INPUT = (AppiumBy.ID, "com.example.app:id/password")
    LOGIN_BUTTON = (AppiumBy.ID, "com.example.app:id/login_button")
    FORGOT_PASSWORD_LINK = (AppiumBy.ID, "com.example.app:id/forgot_password")
    ERROR_MESSAGE = (AppiumBy.ID, "com.example.app:id/error_message")
    
    # Localizadores alternativos para diferentes plataformas
    USERNAME_INPUT_IOS = (AppiumBy.ACCESSIBILITY_ID, "usernameField")
    PASSWORD_INPUT_IOS = (AppiumBy.ACCESSIBILITY_ID, "passwordField")
    LOGIN_BUTTON_IOS = (AppiumBy.ACCESSIBILITY_ID, "loginButton")
    
    def __init__(self, driver: WebDriver):
        super().__init__(driver)
        self.platform = driver.capabilities.get('platformName', '').lower()
    
    def enter_username(self, username):
        """Ingresar nombre de usuario"""
        locator = self._get_platform_locator('username')
        self.send_keys_to_element(locator, username)
    
    def enter_password(self, password):
        """Ingresar contraseña"""
        locator = self._get_platform_locator('password')
        self.send_keys_to_element(locator, password)
    
    def click_login_button(self):
        """Hacer click en botón de login"""
        locator = self._get_platform_locator('login_button')
        self.click_element(locator)
    
    def click_forgot_password(self):
        """Hacer click en enlace de contraseña olvidada"""
        self.click_element(self.FORGOT_PASSWORD_LINK)
    
    def get_error_message(self):
        """Obtener mensaje de error"""
        try:
            return self.get_text(self.ERROR_MESSAGE)
        except TimeoutException:
            return None
    
    def is_error_displayed(self):
        """Verificar si hay error visible"""
        return self.is_element_present(self.ERROR_MESSAGE)
    
    def login(self, username, password):
        """Método completo de login"""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()
        
        # Esperar a que desaparezca la página de login o aparezca error
        time.sleep(2)
        
        if self.is_error_displayed():
            error_msg = self.get_error_message()
            raise Exception(f"Login failed: {error_msg}")
        
        return True
    
    def _get_platform_locator(self, element_type):
        """Obtener localizador según la plataforma"""
        locators = {
            'android': {
                'username': self.USERNAME_INPUT,
                'password': self.PASSWORD_INPUT,
                'login_button': self.LOGIN_BUTTON
            },
            'ios': {
                'username': self.USERNAME_INPUT_IOS,
                'password': self.PASSWORD_INPUT_IOS,
                'login_button': self.LOGIN_BUTTON_IOS
            }
        }
        
        return locators.get(self.platform, locators['android'])[element_type]


class HomePage(BasePage):
    """Página principal después del login"""
    
    # Localizadores
    WELCOME_MESSAGE = (AppiumBy.ID, "com.example.app:id/welcome_text")
    USER_PROFILE = (AppiumBy.ID, "com.example.app:id/user_profile")
    MENU_BUTTON = (AppiumBy.ID, "com.example.app:id/menu_button")
    SEARCH_BUTTON = (AppiumBy.ID, "com.example.app:id/search_button")
    NOTIFICATIONS_BUTTON = (AppiumBy.ID, "com.example.app:id/notifications")
    
    # Navigation menu items
    MENU_SETTINGS = (AppiumBy.XPATH, "//*[@text='Settings']")
    MENU_PROFILE = (AppiumBy.XPATH, "//*[@text='Profile']")
    MENU_LOGOUT = (AppiumBy.XPATH, "//*[@text='Logout']")
    
    def is_welcome_displayed(self):
        """Verificar si mensaje de bienvenida está visible"""
        return self.is_element_present(self.WELCOME_MESSAGE)
    
    def get_welcome_message(self):
        """Obtener texto del mensaje de bienvenida"""
        return self.get_text(self.WELCOME_MESSAGE)
    
    def click_menu_button(self):
        """Abrir menú de navegación"""
        self.click_element(self.MENU_BUTTON)
    
    def click_user_profile(self):
        """Hacer click en perfil de usuario"""
        self.click_element(self.USER_PROFILE)
    
    def search_item(self, search_term):
        """Buscar elemento específico"""
        self.click_element(self.SEARCH_BUTTON)
        
        # Esperar a que aparezca el campo de búsqueda
        search_field = (AppiumBy.ID, "com.example.app:id/search_field")
        self.send_keys_to_element(search_field, search_term)
        
        # Presionar enter o buscar
        search_submit = (AppiumBy.ID, "com.example.app:id/search_submit")
        self.click_element(search_submit)
    
    def open_settings(self):
        """Navegar a configuraciones"""
        self.click_menu_button()
        self.click_element(self.MENU_SETTINGS)
    
    def logout(self):
        """Cerrar sesión"""
        self.click_menu_button()
        self.click_element(self.MENU_LOGOUT)
        
        # Confirmar logout si hay diálogo
        confirm_logout = (AppiumBy.ID, "com.example.app:id/confirm_logout")
        if self.is_element_present(confirm_logout, timeout=3):
            self.click_element(confirm_logout)


class ProductListPage(BasePage):
    """Página de lista de productos"""
    
    # Localizadores
    PRODUCT_LIST = (AppiumBy.ID, "com.example.app:id/product_list")
    PRODUCT_ITEM = (AppiumBy.XPATH, "//android.widget.LinearLayout[contains(@resource-id, 'product_item')]")
    PRODUCT_NAME = (AppiumBy.ID, "com.example.app:id/product_name")
    PRODUCT_PRICE = (AppiumBy.ID, "com.example.app:id/product_price")
    ADD_TO_CART_BUTTON = (AppiumBy.ID, "com.example.app:id/add_to_cart")
    
    def get_product_count(self):
        """Obtener número de productos"""
        products = self.find_elements(self.PRODUCT_ITEM)
        return len(products)
    
    def get_product_info(self, index):
        """Obtener información del producto por índice"""
        products = self.find_elements(self.PRODUCT_ITEM)
        
        if index >= len(products):
            raise IndexError(f"Product index {index} out of range")
        
        product = products[index]
        
        # Obtener elementos dentro del producto
        name_element = product.find_element(AppiumBy.ID, "com.example.app:id/product_name")
        price_element = product.find_element(AppiumBy.ID, "com.example.app:id/product_price")
        
        return {
            'name': name_element.text,
            'price': price_element.text,
            'element': product
        }
    
    def add_product_to_cart(self, product_name):
        """Añadir producto específico al carrito"""
        # Buscar producto por nombre
        product_xpath = f"//android.widget.TextView[@text='{product_name}']/following-sibling::*//android.widget.Button[contains(@resource-id, 'add_to_cart')]"
        add_button_locator = (AppiumBy.XPATH, product_xpath)
        
        self.click_element(add_button_locator)
    
    def scroll_to_product(self, product_name):
        """Scroll hasta encontrar producto específico"""
        return self.scroll_to_element(product_name)


# Factory para crear páginas
class PageFactory:
    """Factory para crear instancias de páginas"""
    
    @staticmethod
    def get_login_page(driver):
        return LoginPage(driver)
    
    @staticmethod
    def get_home_page(driver):
        return HomePage(driver)
    
    @staticmethod
    def get_product_list_page(driver):
        return ProductListPage(driver)


# Ejemplo de uso con test
def example_test_with_pom():
    """Ejemplo de test usando Page Object Model"""
    from appium import webdriver
    
    # Configuración del driver
    desired_caps = {
        "platformName": "Android",
        "platformVersion": "11",
        "deviceName": "Android Emulator",
        "automationName": "UiAutomator2",
        "appPackage": "com.example.app",
        "appActivity": "com.example.app.MainActivity"
    }
    
    driver = webdriver.Remote("http://localhost:4723", desired_caps)
    
    try:
        # Crear páginas usando el factory
        login_page = PageFactory.get_login_page(driver)
        home_page = PageFactory.get_home_page(driver)
        
        # Flujo de login
        print("🔐 Realizando login...")
        login_page.login("testuser@example.com", "password123")
        
        # Verificar que estamos en home
        assert home_page.is_welcome_displayed(), "Home page not loaded"
        welcome_msg = home_page.get_welcome_message()
        print(f"✅ Login exitoso: {welcome_msg}")
        
        # Navegar a configuraciones
        print("⚙️ Navegando a configuraciones...")
        home_page.open_settings()
        
        # Realizar búsqueda
        print("🔍 Realizando búsqueda...")
        home_page.search_item("producto test")
        
        print("✅ Test completado exitosamente")
        
    except Exception as e:
        print(f"❌ Test falló: {str(e)}")
        # Tomar screenshot para debugging
        BasePage(driver).take_screenshot("test_failure")
    
    finally:
        driver.quit()


if __name__ == "__main__":
    example_test_with_pom()