"""
Step Definitions para Calculadora Web Interface
==============================================

Steps para testing BDD de la interfaz web usando Selenium.
"""

import time

from behave import given, then, when
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Configuración del driver


def get_chrome_options():
    """Configuración para Chrome driver"""
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # Ejecutar sin interfaz gráfica
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--window-size=1920,1080")
    return chrome_options


def setup_driver(context):
    """Configurar el driver de Selenium"""
    if not hasattr(context, "driver"):
        chrome_options = get_chrome_options()
        context.driver = webdriver.Chrome(options=chrome_options)
        context.driver.implicitly_wait(10)
        context.wait = WebDriverWait(context.driver, 10)


def get_button_selector(button_text):
    """Obtener selector CSS para botón específico"""
    button_selectors = {
        # Números
        "0": '[data-value="0"]',
        "1": '[data-value="1"]',
        "2": '[data-value="2"]',
        "3": '[data-value="3"]',
        "4": '[data-value="4"]',
        "5": '[data-value="5"]',
        "6": '[data-value="6"]',
        "7": '[data-value="7"]',
        "8": '[data-value="8"]',
        "9": '[data-value="9"]',
        # Operadores
        "+": '[data-action="add"]',
        "-": '[data-action="subtract"]',
        "×": '[data-action="multiply"]',
        "÷": '[data-action="divide"]',
        "=": '[data-action="equals"]',
        ".": '[data-action="decimal"]',
        # Funciones
        "limpiar": '[data-action="clear"]',
        "borrar": '[data-action="backspace"]',
        "cambio de signo": '[data-action="sign"]',
        "raíz cuadrada": 'button:contains("√")',
        "potencia": 'button:contains("x²")',
    }
    return button_selectors.get(button_text, f'button:contains("{button_text}")')


# Background steps


@given("que estoy en la página de la calculadora web")
def step_estoy_en_calculadora(context):
    """Navegar a la página principal de la calculadora"""
    setup_driver(context)
    context.driver.get("http://localhost:5000")


@given("que la calculadora está inicializada")
def step_calculadora_inicializada(context):
    """Verificar que la calculadora está lista para usar"""
    # Esperar a que la calculadora esté completamente cargada
    context.wait.until(EC.presence_of_element_located((By.ID, "display")))


# Verification steps


@then('debería ver el título "{title}"')
def step_ver_titulo(context, title):
    """Verificar el título de la página"""
    assert (
        title in context.driver.title
    ), f"Título esperado '{title}' no encontrado en '{context.driver.title}'"


@then("debería ver la pantalla de la calculadora")
def step_ver_pantalla_calculadora(context):
    """Verificar que la pantalla de calculadora está visible"""
    display = context.driver.find_element(By.ID, "display")
    assert display.is_displayed(), "La pantalla de la calculadora no está visible"


@then('debería ver el display mostrando "{value}"')
def step_ver_display_valor(context, value):
    """Verificar el valor mostrado en el display"""
    display = context.driver.find_element(By.ID, "display")
    actual_value = display.get_attribute("value")
    assert actual_value == value, f"Display esperado '{value}', actual '{actual_value}'"


@then('el display debería mostrar "{expected_value}"')
def step_display_deberia_mostrar(context, expected_value):
    """Verificar que el display muestra el valor esperado"""
    time.sleep(1)  # Esperar a que se procese la operación
    display = context.driver.find_element(By.ID, "display")
    actual_value = display.get_attribute("value")
    assert (
        actual_value == expected_value
    ), f"Display esperado '{expected_value}', actual '{actual_value}'"


@then("debería ver la operación en el historial")
def step_ver_operacion_historial(context):
    """Verificar que la operación aparece en el historial"""
    try:
        # Buscar elementos del historial
        history_container = context.driver.find_element(By.ID, "history-container")
        history_items = history_container.find_elements(By.CLASS_NAME, "history-item")
        assert len(history_items) > 0, "No se encontraron elementos en el historial"
    except Exception:
        # Si no hay historial visible, al menos verificar que el cálculo se procesó
        result_display = context.driver.find_element(By.ID, "result-display")
        assert result_display.text != "", "No hay resultado visible"


# Action steps


@when('hago clic en el botón "{button}"')
def step_hacer_clic_boton(context, button):
    """Hacer clic en un botón específico de la calculadora"""
    selector = get_button_selector(button)

    try:
        # Primero intentar con el selector específico
        if selector.startswith("["):
            element = context.driver.find_element(By.CSS_SELECTOR, selector)
        else:
            # Para selectores que contienen texto
            element = context.driver.find_element(
                By.XPATH, f"//button[contains(text(), '{button}')]"
            )

        # Scroll al elemento si es necesario
        context.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        time.sleep(0.5)

        # Hacer clic
        element.click()
        time.sleep(0.5)  # Esperar a que se procese la acción

    except Exception as e:
        # Fallback: buscar por texto contenido
        try:
            element = context.driver.find_element(
                By.XPATH, f"//button[contains(., '{button}')]"
            )
            element.click()
            time.sleep(0.5)
        except Exception:
            raise AssertionError(f"No se pudo encontrar el botón '{button}': {e}")


@when('ingreso "{text}" en la calculadora')
def step_ingresar_texto(context, text):
    """Ingresar texto directamente en la calculadora"""
    display = context.driver.find_element(By.ID, "display")
    display.clear()
    display.send_keys(text)


@when("presiono la tecla Enter")
def step_presionar_enter(context):
    """Presionar la tecla Enter"""
    display = context.driver.find_element(By.ID, "display")
    display.send_keys(Keys.RETURN)


@when("presiono la tecla Escape")
def step_presionar_escape(context):
    """Presionar la tecla Escape para limpiar"""
    display = context.driver.find_element(By.ID, "display")
    display.send_keys(Keys.ESCAPE)


@when("espero {seconds:d} segundos")
def step_esperar_segundos(context, seconds):
    """Esperar un número específico de segundos"""
    time.sleep(seconds)


# Error handling steps


@then("debería ver un mensaje de error")
def step_ver_mensaje_error(context):
    """Verificar que se muestra un mensaje de error"""
    try:
        # Buscar en el display de resultado
        result_display = context.driver.find_element(By.ID, "result-display")
        assert (
            "error" in result_display.text.lower() or "Error" in result_display.text
        ), "No se encontró mensaje de error"
    except Exception:
        # Buscar toasts o modales de error
        try:
            error_elements = context.driver.find_elements(By.CLASS_NAME, "alert-danger")
            error_elements.extend(context.driver.find_elements(By.CLASS_NAME, "toast"))
            error_elements.extend(context.driver.find_elements(By.CLASS_NAME, "modal"))

            assert len(error_elements) > 0, "No se encontró mensaje de error"
        except Exception:
            raise AssertionError("No se encontró mensaje de error en ningún formato")


@then('el display debería mostrar "Error" o un mensaje similar')
def step_display_mostrar_error(context):
    """Verificar que el display muestra error"""
    display = context.driver.find_element(By.ID, "display")
    result_display = context.driver.find_element(By.ID, "result-display")

    display_value = display.get_attribute("value").lower()
    result_value = result_display.text.lower()

    assert (
        "error" in display_value
        or "error" in result_value
        or "infinito" in display_value
        or "infinito" in result_value
        or "nan" in display_value
        or "nan" in result_value
    ), (
        f"No se encontró mensaje de error. Display: '{display_value}',"
        f" Result: '{result_value}'"
    )


# Advanced functionality steps


@when('realizo la operación "{operation}"')
def step_realizar_operacion(context, operation):
    """Realizar una operación completa como '5 + 3 ='"""
    for char in operation:
        if char == " ":
            continue
        elif char == "=":
            step_hacer_clic_boton(context, "=")
        elif char in "0123456789":
            step_hacer_clic_boton(context, char)
        elif char == "+":
            step_hacer_clic_boton(context, "+")
        elif char == "-":
            step_hacer_clic_boton(context, "-")
        elif char == "*":
            step_hacer_clic_boton(context, "×")
        elif char == "/":
            step_hacer_clic_boton(context, "÷")
        elif char == ".":
            step_hacer_clic_boton(context, ".")


@when("limpio la calculadora")
def step_limpiar_calculadora(context):
    """Limpiar la calculadora"""
    step_hacer_clic_boton(context, "limpiar")


@then("el historial debería contener {count:d} operaciones")
def step_historial_contiene_operaciones(context, count):
    """Verificar número de operaciones en el historial"""
    try:
        history_container = context.driver.find_element(By.ID, "history-container")
        history_items = history_container.find_elements(By.CLASS_NAME, "history-item")
        assert (
            len(history_items) == count
        ), f"Esperado {count} operaciones, encontrado {len(history_items)}"
    except Exception:
        # Si no hay historial visible, verificar que count sea 0
        assert (
            count == 0
        ), f"No se encontró historial pero se esperaba {count} operaciones"


@when("navego a la página de historial")
def step_navegar_historial(context):
    """Navegar a la página de historial"""
    context.driver.get("http://localhost:5000/history")


@then("debería ver la lista completa del historial")
def step_ver_lista_historial(context):
    """Verificar que se muestra la página de historial"""
    # Verificar que estamos en la página correcta
    assert (
        "historial" in context.driver.current_url.lower()
        or "history" in context.driver.current_url.lower()
    )

    # Verificar elementos de la página de historial
    try:
        history_section = context.driver.find_element(By.ID, "history-list")
        assert history_section.is_displayed(), "La sección de historial no está visible"
    except Exception:
        # Verificar título alternativo
        title_elements = context.driver.find_elements(By.TAG_NAME, "h2")
        found_history_title = any(
            "historial" in elem.text.lower() for elem in title_elements
        )
        assert found_history_title, "No se encontró el título de historial"


# Cleanup


@when("cierro el navegador")
def step_cerrar_navegador(context):
    """Cerrar el navegador"""
    if hasattr(context, "driver"):
        context.driver.quit()
        del context.driver


@then('el display debería mostrar "{expected_value}"')
def step_display_mostrar_valor(context, expected_value):
    """Verificar valor esperado en display"""
    step_ver_display_valor(context, expected_value)


# Interaction steps


@when('hago clic en el botón "{button_text}"')
def step_click_boton(context, button_text):
    """Hacer clic en un botón específico de la calculadora"""
    if button_text.isdigit():
        # Para números, usar data-value
        selector = f'[data-value="{button_text}"]'
    else:
        # Para operadores y funciones, usar mapeo específico
        selector = get_button_selector(button_text)

    try:
        if selector.startswith("button:contains"):
            # Para selectores que usan :contains (necesita JavaScript)
            text = selector.split('"')[1]
            button = context.driver.find_element(
                By.XPATH, f'//button[contains(text(), "{text}")]'
            )
        else:
            button = context.driver.find_element(By.CSS_SELECTOR, selector)

        # Hacer scroll al elemento si es necesario
        context.driver.execute_script("arguments[0].scrollIntoView(true);", button)

        # Esperar que el elemento sea clickeable
        context.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, selector)))

        # Hacer clic
        button.click()

        # Pequeña pausa para permitir que se actualice la UI
        time.sleep(0.1)

    except Exception as e:
        raise AssertionError(f"No se pudo hacer clic en el botón '{button_text}': {e}")


@when("hago clic en el botón de limpiar")
def step_click_limpiar(context):
    """Hacer clic en el botón de limpiar"""
    step_click_boton(context, "limpiar")


@when("hago clic en el botón de borrar")
def step_click_borrar(context):
    """Hacer clic en el botón de borrar (backspace)"""
    step_click_boton(context, "borrar")


@when("hago clic en el botón de cambio de signo")
def step_click_cambio_signo(context):
    """Hacer clic en el botón de cambio de signo"""
    step_click_boton(context, "cambio de signo")


@when("hago clic en el botón de raíz cuadrada")
def step_click_raiz_cuadrada(context):
    """Hacer clic en el botón de raíz cuadrada"""
    button = context.driver.find_element(By.XPATH, '//button[text()="√"]')
    button.click()
    time.sleep(0.5)  # Esperar a que se procese la operación


@when("hago clic en el botón de potencia")
def step_click_potencia(context):
    """Hacer clic en el botón de potencia"""
    button = context.driver.find_element(By.XPATH, '//button[text()="x²"]')
    button.click()
    time.sleep(0.5)


# Input helper steps


@given('que he ingresado "{value}"')
def step_he_ingresado_valor(context, value):
    """Ingresar un valor específico en la calculadora"""
    for char in value:
        if char.isdigit() or char == ".":
            step_click_boton(context, char)


# Keyboard interaction steps


@when('presiono la tecla "{key}"')
def step_presionar_tecla(context, key):
    """Simular presión de tecla"""
    display = context.driver.find_element(By.ID, "display")

    key_mapping = {
        "Enter": Keys.ENTER,
        "Escape": Keys.ESCAPE,
        "Backspace": Keys.BACKSPACE,
    }

    if key in key_mapping:
        display.send_keys(key_mapping[key])
    else:
        display.send_keys(key)

    time.sleep(0.1)


# Error handling steps


@then("debería ver un mensaje de error")
def step_ver_mensaje_error(context):  # noqa: F811  # pylint: disable=function-redefined
    """Verificar que aparece un mensaje de error"""
    # Esperar a que aparezca el modal de error o mensaje de error
    try:
        context.wait.until(EC.presence_of_element_located((By.ID, "errorModal")))
        modal = context.driver.find_element(By.ID, "errorModal")
        assert "show" in modal.get_attribute("class"), "Modal de error no está visible"
    except Exception:
        # Alternativamente, buscar mensajes de error en alerts
        alerts = context.driver.find_elements(By.CSS_SELECTOR, ".alert-danger")
        assert len(alerts) > 0, "No se encontró mensaje de error"


@then('el error debería contener "{error_text}"')
def step_error_contener_texto(context, error_text):
    """Verificar que el error contiene el texto específico"""
    try:
        error_message = context.driver.find_element(By.ID, "error-message")
        assert error_text in error_message.text, f"Error no contiene '{error_text}'"
    except Exception:
        # Buscar en alerts si no hay modal
        alerts = context.driver.find_elements(By.CSS_SELECTOR, ".alert-danger")
        found = any(error_text in alert.text for alert in alerts)
        assert found, f"Error no contiene '{error_text}'"


# Expression and history steps


@then("no debería haber ninguna expresión mostrada")
def step_no_expresion_mostrada(context):
    """Verificar que no hay expresión mostrada"""
    expression_display = context.driver.find_element(
        By.CSS_SELECTOR, ".display-expression small"
    )
    assert (
        expression_display.text.strip() == ""
    ), "Hay una expresión mostrada cuando no debería"


@then("debería ver la operación en el historial")
def step_ver_operacion_historial(  # noqa: F811  # pylint: disable=function-redefined
    context,
):
    """Verificar que la operación aparece en el historial"""
    time.sleep(1)  # Esperar a que se actualice el historial
    history_items = context.driver.find_elements(By.CSS_SELECTOR, ".history-item")
    assert len(history_items) > 0, "No hay operaciones en el historial"


@when('realizo la operación "{operation}"')
def step_realizar_operacion(  # noqa: F811  # pylint: disable=function-redefined
    context, operation
):
    """Realizar una operación completa (ej: "5 + 3 = 8")"""
    # Parsear la operación
    parts = operation.split()
    if len(parts) >= 5:  # formato: número operador número = resultado
        num1, op, num2 = parts[0], parts[1], parts[2]

        # Ingresar la operación
        for char in num1:
            step_click_boton(context, char)

        step_click_boton(context, op)

        for char in num2:
            step_click_boton(context, char)

        step_click_boton(context, "=")

        time.sleep(0.5)  # Esperar a que se procese


@then("debería ver {count:d} operaciones en el historial rápido")
def step_ver_operaciones_historial(context, count):
    """Verificar número de operaciones en historial rápido"""
    time.sleep(1)
    history_items = context.driver.find_elements(By.CSS_SELECTOR, ".history-item")
    assert (
        len(history_items) == count
    ), f"Se esperaban {count} operaciones, se encontraron {len(history_items)}"


@then('la primera operación debería ser "{operation}"')
def step_primera_operacion(context, operation):
    """Verificar la primera operación en el historial"""
    first_item = context.driver.find_element(
        By.CSS_SELECTOR, ".history-item:first-child .text-white"
    )
    assert (
        operation in first_item.text
    ), f"Primera operación no coincide: {first_item.text}"


@then('la segunda operación debería ser "{operation}"')
def step_segunda_operacion(context, operation):
    """Verificar la segunda operación en el historial"""
    items = context.driver.find_elements(By.CSS_SELECTOR, ".history-item .text-white")
    if len(items) >= 2:
        assert (
            operation in items[1].text
        ), f"Segunda operación no coincide: {items[1].text}"
    else:
        raise AssertionError("No hay segunda operación en el historial")


# Navigation steps


@given("que he realizado algunas operaciones")
def step_he_realizado_operaciones(context):
    """Realizar algunas operaciones de prueba"""
    step_realizar_operacion(context, "5 + 3 = 8")
    step_realizar_operacion(context, "10 × 2 = 20")


@when('hago clic en el enlace "{link_text}"')
def step_click_enlace(context, link_text):
    """Hacer clic en un enlace"""
    link = context.driver.find_element(By.LINK_TEXT, link_text)
    link.click()


@then("debería estar en la página de historial")
def step_en_pagina_historial(context):
    """Verificar que estamos en la página de historial"""
    assert (
        "/history" in context.driver.current_url
    ), "No estoy en la página de historial"


@then("debería ver todas las operaciones realizadas")
def step_ver_todas_operaciones(context):
    """Verificar que se muestran todas las operaciones"""
    # Verificar que hay elementos de historial en la página
    history_elements = context.driver.find_elements(
        By.CSS_SELECTOR, ".history-item, .list-group-item"
    )
    assert (
        len(history_elements) > 0
    ), "No se muestran operaciones en la página de historial"


# Theme and UI steps


@when("hago clic en el botón de cambio de tema")
def step_click_cambio_tema(context):
    """Hacer clic en el botón de cambio de tema"""
    theme_button = context.driver.find_element(
        By.CSS_SELECTOR, 'button[onclick="toggleTheme()"]'
    )
    theme_button.click()
    time.sleep(0.5)


@then("el tema debería cambiar de claro a oscuro")
def step_tema_claro_a_oscuro(context):
    """Verificar cambio de tema claro a oscuro"""
    body = context.driver.find_element(By.TAG_NAME, "body")
    assert "dark-theme" in body.get_attribute("class"), "El tema no cambió a oscuro"


@then("el tema debería cambiar de oscuro a claro")
def step_tema_oscuro_a_claro(context):
    """Verificar cambio de tema oscuro a claro"""
    body = context.driver.find_element(By.TAG_NAME, "body")
    assert "dark-theme" not in body.get_attribute("class"), "El tema no cambió a claro"


# Responsive design steps


@when("cambio el tamaño de la ventana a móvil")
def step_cambiar_tamano_movil(context):
    """Cambiar el tamaño de ventana para simular móvil"""
    context.driver.set_window_size(375, 667)  # iPhone 6/7/8 size
    time.sleep(0.5)


@then("la calculadora debería adaptarse al tamaño de pantalla")
def step_calculadora_adaptada(context):
    """Verificar que la calculadora se adapta al tamaño"""
    calculator = context.driver.find_element(By.CSS_SELECTOR, ".calculator-container")
    assert calculator.is_displayed(), "La calculadora no está visible en móvil"


@then("todos los botones deberían seguir siendo clickeables")
def step_botones_clickeables(context):
    """Verificar que los botones siguen siendo clickeables"""
    buttons = context.driver.find_elements(By.CSS_SELECTOR, ".calc-btn")
    assert len(buttons) > 0, "No se encontraron botones de calculadora"

    # Probar algunos botones críticos
    for button_text in ["1", "2", "+", "="]:
        try:
            step_click_boton(context, button_text)
        except Exception:
            raise AssertionError(
                f"Botón '{button_text}' no es clickeable en vista móvil"
            )
