Feature: Calculadora Web Interface
  Como un usuario final
  Quiero usar la interface web de la calculadora
  Para realizar cálculos básicos de forma visual

  Background:
    Given que estoy en la página de la calculadora web
    And que la calculadora está inicializada

  @smoke @web
  Scenario: Verificar que la página carga correctamente
    Then debería ver el título "Calculadora Web"
    And debería ver la pantalla de la calculadora
    And debería ver el display mostrando "0"

  @web @basic
  Scenario: Realizar suma básica con interfaz web
    When hago clic en el botón "5"
    And hago clic en el botón "+"
    And hago clic en el botón "3"
    And hago clic en el botón "="
    Then el display debería mostrar "8"
    And debería ver la operación en el historial

  @web @basic
  Scenario: Realizar resta con interfaz web
    When hago clic en el botón "10"
    And hago clic en el botón "-"
    And hago clic en el botón "4"
    And hago clic en el botón "="
    Then el display debería mostrar "6"

  @web @basic
  Scenario: Realizar multiplicación con interfaz web
    When hago clic en el botón "6"
    And hago clic en el botón "×"
    And hago clic en el botón "7"
    And hago clic en el botón "="
    Then el display debería mostrar "42"

  @web @basic
  Scenario: Realizar división con interfaz web
    When hago clic en el botón "15"
    And hago clic en el botón "÷"
    And hago clic en el botón "3"
    And hago clic en el botón "="
    Then el display debería mostrar "5"

  @web @error
  Scenario: Manejar división por cero
    When hago clic en el botón "5"
    And hago clic en el botón "÷"
    And hago clic en el botón "0"
    And hago clic en el botón "="
    Then debería ver un mensaje de error
    And el error debería contener "No se puede dividir por cero"

  @web @function
  Scenario: Usar función de limpiar
    Given que he ingresado "123"
    When hago clic en el botón de limpiar
    Then el display debería mostrar "0"
    And no debería haber ninguna expresión mostrada

  @web @function
  Scenario: Usar función de borrar (backspace)
    Given que he ingresado "123"
    When hago clic en el botón de borrar
    Then el display debería mostrar "12"

  @web @function
  Scenario: Cambiar signo de número
    Given que he ingresado "5"
    When hago clic en el botón de cambio de signo
    Then el display debería mostrar "-5"
    When hago clic en el botón de cambio de signo
    Then el display debería mostrar "5"

  @web @decimal
  Scenario: Trabajar con números decimales
    When hago clic en el botón "3"
    And hago clic en el botón "."
    And hago clic en el botón "14"
    And hago clic en el botón "+"
    And hago clic en el botón "2"
    And hago clic en el botón "."
    And hago clic en el botón "86"
    And hago clic en el botón "="
    Then el display debería mostrar "6"

  @web @keyboard
  Scenario: Usar teclado para ingresar números
    When presiono la tecla "5"
    And presiono la tecla "+"
    And presiono la tecla "3"
    And presiono la tecla "Enter"
    Then el display debería mostrar "8"

  @web @keyboard
  Scenario: Limpiar con tecla Escape
    Given que he ingresado "123"
    When presiono la tecla "Escape"
    Then el display debería mostrar "0"

  @web @history
  Scenario: Verificar historial de operaciones
    When realizo la operación "5 + 3 = 8"
    And realizo la operación "10 - 2 = 8"
    Then debería ver 2 operaciones en el historial rápido
    And la primera operación debería ser "10 - 2 = 8"
    And la segunda operación debería ser "5 + 3 = 8"

  @web @navigation
  Scenario: Navegar a página de historial
    Given que he realizado algunas operaciones
    When hago clic en el enlace "Historial"
    Then debería estar en la página de historial
    And debería ver todas las operaciones realizadas

  @web @theme
  Scenario: Cambiar tema de la calculadora
    When hago clic en el botón de cambio de tema
    Then el tema debería cambiar de claro a oscuro
    When hago clic en el botón de cambio de tema
    Then el tema debería cambiar de oscuro a claro

  @web @advanced
  Scenario: Usar funciones avanzadas - Raíz cuadrada
    When hago clic en el botón "9"
    And hago clic en el botón de raíz cuadrada
    Then el display debería mostrar "3"

  @web @advanced
  Scenario: Usar funciones avanzadas - Potencia
    When hago clic en el botón "4"
    And hago clic en el botón de potencia
    Then el display debería mostrar "16"

  @web @responsive
  Scenario: Verificar que la calculadora es responsive
    When cambio el tamaño de la ventana a móvil
    Then la calculadora debería adaptarse al tamaño de pantalla
    And todos los botones deberían seguir siendo clickeables

  Scenario Outline: Realizar múltiples operaciones básicas
    When hago clic en el botón "<numero1>"
    And hago clic en el botón "<operador>"
    And hago clic en el botón "<numero2>"
    And hago clic en el botón "="
    Then el display debería mostrar "<resultado>"

    Examples:
      | numero1 | operador | numero2 | resultado |
      | 2       | +        | 3       | 5         |
      | 8       | -        | 3       | 5         |
      | 4       | ×        | 5       | 20        |
      | 20      | ÷        | 4       | 5         |
      | 7       | +        | 0       | 7         |
      | 0       | ×        | 9       | 0         |
