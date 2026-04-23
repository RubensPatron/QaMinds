"""
Demostración de gestos táctiles con Appium
Incluye tap, swipe, scroll, pinch/zoom y gestos avanzados
"""

from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy
from appium.webdriver.common.touch_action import TouchAction
from selenium.webdriver.common.actions import interaction
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from selenium.webdriver.common.actions.pointer_input import PointerInput
import time


class GesturesDemo:
    """Demostración de gestos táctiles móviles"""
    
    def __init__(self, driver):
        self.driver = driver
    
    def tap_gesture(self, element=None, x=None, y=None):
        """Gesto de tap simple"""
        action = TouchAction(self.driver)
        
        if element:
            action.tap(element).perform()
            print("✅ Tap en elemento realizado")
        elif x and y:
            action.tap(x=x, y=y).perform()
            print(f"✅ Tap en coordenadas ({x}, {y}) realizado")
    
    def long_press_gesture(self, element, duration=2000):
        """Gesto de presión prolongada"""
        action = TouchAction(self.driver)
        action.long_press(element, duration=duration).perform()
        print(f"✅ Long press de {duration}ms realizado")
    
    def swipe_gesture(self, start_x, start_y, end_x, end_y, duration=1000):
        """Gesto de deslizamiento"""
        self.driver.swipe(start_x, start_y, end_x, end_y, duration)
        print(f"✅ Swipe desde ({start_x}, {start_y}) a ({end_x}, {end_y})")
    
    def swipe_left(self):
        """Deslizar hacia la izquierda"""
        size = self.driver.get_window_size()
        start_x = size['width'] * 0.8
        start_y = size['height'] * 0.5
        end_x = size['width'] * 0.2
        end_y = size['height'] * 0.5
        
        self.swipe_gesture(start_x, start_y, end_x, end_y)
        print("✅ Swipe left realizado")
    
    def swipe_right(self):
        """Deslizar hacia la derecha"""
        size = self.driver.get_window_size()
        start_x = size['width'] * 0.2
        start_y = size['height'] * 0.5
        end_x = size['width'] * 0.8
        end_y = size['height'] * 0.5
        
        self.swipe_gesture(start_x, start_y, end_x, end_y)
        print("✅ Swipe right realizado")
    
    def swipe_up(self):
        """Deslizar hacia arriba"""
        size = self.driver.get_window_size()
        start_x = size['width'] * 0.5
        start_y = size['height'] * 0.8
        end_x = size['width'] * 0.5
        end_y = size['height'] * 0.2
        
        self.swipe_gesture(start_x, start_y, end_x, end_y)
        print("✅ Swipe up realizado")
    
    def swipe_down(self):
        """Deslizar hacia abajo"""
        size = self.driver.get_window_size()
        start_x = size['width'] * 0.5
        start_y = size['height'] * 0.2
        end_x = size['width'] * 0.5
        end_y = size['height'] * 0.8
        
        self.swipe_gesture(start_x, start_y, end_x, end_y)
        print("✅ Swipe down realizado")
    
    def scroll_to_element(self, element_text, max_scrolls=5):
        """Scroll hasta encontrar un elemento"""
        for i in range(max_scrolls):
            try:
                element = self.driver.find_element(
                    AppiumBy.XPATH, 
                    f"//*[@text='{element_text}']"
                )
                return element
            except:
                self.swipe_up()
                time.sleep(1)
        
        raise Exception(f"Element '{element_text}' not found after {max_scrolls} scrolls")
    
    def pinch_zoom_in(self, element):
        """Gesto de zoom in (pellizcar para acercar)"""
        action = ActionBuilder(self.driver)
        
        # Obtener centro del elemento
        location = element.location
        size = element.size
        center_x = location['x'] + size['width'] // 2
        center_y = location['y'] + size['height'] // 2
        
        # Crear dos pointers para multi-touch
        pointer1 = PointerInput(interaction.POINTER_TOUCH, "finger1")
        pointer2 = PointerInput(interaction.POINTER_TOUCH, "finger2")
        
        # Posiciones iniciales (dedos juntos)
        start1_x, start1_y = center_x - 50, center_y - 50
        start2_x, start2_y = center_x + 50, center_y + 50
        
        # Posiciones finales (dedos separados)
        end1_x, end1_y = center_x - 100, center_y - 100
        end2_x, end2_y = center_x + 100, center_y + 100
        
        # Crear secuencia de gestos
        action.add_pointer_input(pointer1)
        action.add_pointer_input(pointer2)
        
        # Primer dedo
        pointer1.create_pointer_move(duration=0, x=start1_x, y=start1_y)
        pointer1.create_pointer_down()
        pointer1.create_pointer_move(duration=500, x=end1_x, y=end1_y)
        pointer1.create_pointer_up()
        
        # Segundo dedo
        pointer2.create_pointer_move(duration=0, x=start2_x, y=start2_y)
        pointer2.create_pointer_down()
        pointer2.create_pointer_move(duration=500, x=end2_x, y=end2_y)
        pointer2.create_pointer_up()
        
        action.perform()
        print("✅ Pinch zoom in realizado")
    
    def pinch_zoom_out(self, element):
        """Gesto de zoom out (pellizcar para alejar)"""
        action = ActionBuilder(self.driver)
        
        # Obtener centro del elemento
        location = element.location
        size = element.size
        center_x = location['x'] + size['width'] // 2
        center_y = location['y'] + size['height'] // 2
        
        # Crear dos pointers
        pointer1 = PointerInput(interaction.POINTER_TOUCH, "finger1")
        pointer2 = PointerInput(interaction.POINTER_TOUCH, "finger2")
        
        # Posiciones iniciales (dedos separados)
        start1_x, start1_y = center_x - 100, center_y - 100
        start2_x, start2_y = center_x + 100, center_y + 100
        
        # Posiciones finales (dedos juntos)
        end1_x, end1_y = center_x - 50, center_y - 50
        end2_x, end2_y = center_x + 50, center_y + 50
        
        action.add_pointer_input(pointer1)
        action.add_pointer_input(pointer2)
        
        # Primer dedo
        pointer1.create_pointer_move(duration=0, x=start1_x, y=start1_y)
        pointer1.create_pointer_down()
        pointer1.create_pointer_move(duration=500, x=end1_x, y=end1_y)
        pointer1.create_pointer_up()
        
        # Segundo dedo
        pointer2.create_pointer_move(duration=0, x=start2_x, y=start2_y)
        pointer2.create_pointer_down()
        pointer2.create_pointer_move(duration=500, x=end2_x, y=end2_y)
        pointer2.create_pointer_up()
        
        action.perform()
        print("✅ Pinch zoom out realizado")
    
    def drag_and_drop(self, source_element, target_element):
        """Gesto de arrastrar y soltar"""
        action = TouchAction(self.driver)
        action.long_press(source_element).move_to(target_element).release().perform()
        print("✅ Drag and drop realizado")
    
    def multi_finger_tap(self, x, y, fingers=2):
        """Tap con múltiples dedos"""
        action = ActionBuilder(self.driver)
        
        for i in range(fingers):
            pointer = PointerInput(interaction.POINTER_TOUCH, f"finger{i+1}")
            action.add_pointer_input(pointer)
            
            # Offset ligeramente cada dedo
            offset_x = x + (i * 10)
            offset_y = y + (i * 10)
            
            pointer.create_pointer_move(duration=0, x=offset_x, y=offset_y)
            pointer.create_pointer_down()
            pointer.create_pointer_up()
        
        action.perform()
        print(f"✅ Multi-finger tap con {fingers} dedos realizado")
    
    def draw_pattern(self, points, duration_between_points=100):
        """Dibujar un patrón conectando puntos"""
        if len(points) < 2:
            print("❌ Se necesitan al menos 2 puntos")
            return
        
        action = TouchAction(self.driver)
        
        # Comenzar en el primer punto
        start_point = points[0]
        action.press(x=start_point[0], y=start_point[1])
        
        # Moverse a través de los puntos
        for point in points[1:]:
            action.move_to(x=point[0], y=point[1])
            action.wait(duration_between_points)
        
        # Soltar al final
        action.release().perform()
        print(f"✅ Patrón dibujado a través de {len(points)} puntos")


# Ejemplo de uso
def demo_gestures():
    """Demostración de gestos"""
    
    # Configuración para Android
    desired_caps = {
        "platformName": "Android",
        "platformVersion": "11",
        "deviceName": "Android Emulator",
        "automationName": "UiAutomator2",
        "appPackage": "com.android.settings",
        "appActivity": "com.android.settings.Settings"
    }
    
    driver = webdriver.Remote("http://localhost:4723", desired_caps)
    
    try:
        gestures = GesturesDemo(driver)
        
        print("🎯 Demostración de gestos táctiles iniciada")
        
        # Tap en coordenadas específicas
        gestures.tap_gesture(x=200, y=300)
        time.sleep(1)
        
        # Swipes direccionales
        gestures.swipe_down()
        time.sleep(1)
        
        gestures.swipe_up()
        time.sleep(1)
        
        gestures.swipe_left()
        time.sleep(1)
        
        gestures.swipe_right()
        time.sleep(1)
        
        # Multi-finger tap
        gestures.multi_finger_tap(400, 600, fingers=3)
        time.sleep(1)
        
        # Dibujar un cuadrado
        square_points = [
            (200, 200),  # Top-left
            (400, 200),  # Top-right
            (400, 400),  # Bottom-right
            (200, 400),  # Bottom-left
            (200, 200)   # Back to start
        ]
        gestures.draw_pattern(square_points)
        
        print("✅ Demostración de gestos completada")
        
    except Exception as e:
        print(f"❌ Error en demostración: {str(e)}")
    
    finally:
        driver.quit()


if __name__ == "__main__":
    demo_gestures()