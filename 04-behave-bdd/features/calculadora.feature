Feature: Calculadora básica
  Como un usuario
  Quiero realizar operaciones matemáticas
  Para obtener resultados precisos

  Background:
    Given que tengo una calculadora

  @calculadora @basico
  Scenario: Suma de números positivos
    When sumo 5 y 3
    Then el resultado debería ser 8

  @calculadora @basico
  Scenario: Resta de números
    When resto 10 menos 4
    Then el resultado debería ser 6

  @calculadora @avanzado
  Scenario: División por cero
    When divido 10 entre 0
    Then debería obtener un error
    And el mensaje debería ser "No se puede dividir por cero"

  @calculadora @data_driven
  Scenario Outline: Operaciones con múltiples datos
    When <operacion> <numero1> y <numero2>
    Then el resultado debería ser <resultado>

    Examples: Sumas
      | operacion | numero1 | numero2 | resultado |
      | sumo      | 2       | 3       | 5         |
      | sumo      | 10      | 15      | 25        |
      | sumo      | -5      | 8       | 3         |

    Examples: Multiplicaciones
      | operacion    | numero1 | numero2 | resultado |
      | multiplico   | 3       | 4       | 12        |
      | multiplico   | 7       | 6       | 42        |
      | multiplico   | -2      | 5       | -10       |
  Como un usuario
  Quiero poder realizar cálculos básicos
  Para obtener resultados matemáticos correctos

  Background:
    Given que tengo una calculadora

  @smoke @calculadora
  Scenario: Suma de dos números positivos
    Given que tengo el número 5
    When sumo el número 3
    Then el resultado debería ser 8

  @calculadora
  Scenario: División por cero
    Given que tengo el número 10
    When divido por el número 0
    Then debería obtener un error "No se puede dividir por cero"

  @calculadora
  Scenario Outline: Operaciones múltiples
    Given que tengo el número <numero1>
    When <operacion> el número <numero2>
    Then el resultado debería ser <resultado>

    Examples:
      | numero1 | operacion | numero2 | resultado |
      | 10      | sumo      | 5       | 15        |
      | 10      | resto     | 3       | 7         |
      | 6       | multiplico| 4       | 24        |
      | 15      | divido    | 3       | 5         |

  @edge-cases
  Scenario: Operaciones con números negativos
    Given que tengo el número -5
    When sumo el número -3
    Then el resultado debería ser -8
