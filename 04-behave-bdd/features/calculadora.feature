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
