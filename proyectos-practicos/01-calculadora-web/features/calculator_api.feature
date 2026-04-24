Feature: API REST de Calculadora
  Como un desarrollador
  Quiero usar la API REST de calculadora
  Para integrar cálculos en mi aplicación

  Background:
    Given que la API de calculadora está disponible

  @api @smoke
  Scenario: Verificar health check de la API
    When envío GET a "/api/health"
    Then debería recibir status code 200
    And el response debería contener "status": "healthy"

  @api @basic
  Scenario: Realizar suma a través de API
    When envío POST a "/api/calculate" con payload:
      """
      {
        "operation": "add",
        "a": 5,
        "b": 3
      }
      """
    Then debería recibir status code 200
    And el resultado debería ser 8
    And el response debería contener el timestamp

  @api @basic
  Scenario: Realizar resta a través de API
    When envío POST a "/api/calculate" con payload:
      """
      {
        "operation": "subtract",
        "a": 10,
        "b": 4
      }
      """
    Then debería recibir status code 200
    And el resultado debería ser 6

  @api @basic
  Scenario: Realizar multiplicación a través de API
    When envío POST a "/api/calculate" con payload:
      """
      {
        "operation": "multiply",
        "a": 6,
        "b": 7
      }
      """
    Then debería recibir status code 200
    And el resultado debería ser 42

  @api @basic
  Scenario: Realizar división a través de API
    When envío POST a "/api/calculate" con payload:
      """
      {
        "operation": "divide",
        "a": 15,
        "b": 3
      }
      """
    Then debería recibir status code 200
    And el resultado debería ser 5

  @api @error
  Scenario: Manejar división por cero en API
    When envío POST a "/api/calculate" con payload:
      """
      {
        "operation": "divide",
        "a": 5,
        "b": 0
      }
      """
    Then debería recibir status code 400
    And el response debería contener error "No se puede dividir por cero"

  @api @validation
  Scenario: Validar operación inválida
    When envío POST a "/api/calculate" con payload:
      """
      {
        "operation": "invalid",
        "a": 5,
        "b": 3
      }
      """
    Then debería recibir status code 400
    And el response debería contener error "Invalid operation"

  @api @validation
  Scenario: Validar números inválidos
    When envío POST a "/api/calculate" con payload:
      """
      {
        "operation": "add",
        "a": "not_a_number",
        "b": 3
      }
      """
    Then debería recibir status code 400
    And el response debería contener error "Invalid numbers"

  @api @validation
  Scenario: Validar JSON vacío
    When envío POST a "/api/calculate" sin payload
    Then debería recibir status code 400
    And el response debería contener error "No JSON data provided"

  @api @validation
  Scenario: Validar campos faltantes
    When envío POST a "/api/calculate" con payload:
      """
      {
        "operation": "add",
        "a": 5
      }
      """
    Then debería recibir status code 400
    And el response debería contener error "Invalid numbers"

  @api @history
  Scenario: Obtener historial vacío
    Given que limpio el historial
    When envío GET a "/api/history"
    Then debería recibir status code 200
    And el response debería contener "count": 0
    And el historial debería estar vacío

  @api @history
  Scenario: Obtener historial con operaciones
    Given que realizo operación suma 5 + 3
    And que realizo operación resta 10 - 4
    When envío GET a "/api/history"
    Then debería recibir status code 200
    And el response debería contener "count": 2
    And el historial debería contener 2 operaciones

  @api @history
  Scenario: Limpiar historial
    Given que tengo operaciones en el historial
    When envío DELETE a "/api/history"
    Then debería recibir status code 200
    And el response debería contener "message": "History cleared"
    And el "cleared_count" debería ser mayor que 0

  @api @decimals
  Scenario: Trabajar con números decimales
    When envío POST a "/api/calculate" con payload:
      """
      {
        "operation": "add",
        "a": 3.14,
        "b": 2.86
      }
      """
    Then debería recibir status code 200
    And el resultado debería ser 6

  @api @negative
  Scenario: Trabajar con números negativos
    When envío POST a "/api/calculate" con payload:
      """
      {
        "operation": "add",
        "a": -5,
        "b": 3
      }
      """
    Then debería recibir status code 200
    And el resultado debería ser -2

  @api @large_numbers
  Scenario: Trabajar con números grandes
    When envío POST a "/api/calculate" con payload:
      """
      {
        "operation": "multiply",
        "a": 999999,
        "b": 999999
      }
      """
    Then debería recibir status code 200
    And el resultado debería ser 999998000001

  @api @zero
  Scenario: Operaciones con cero
    When envío POST a "/api/calculate" con payload:
      """
      {
        "operation": "multiply",
        "a": 0,
        "b": 9999
      }
      """
    Then debería recibir status code 200
    And el resultado debería ser 0

  @api @session
  Scenario: Historial por sesión
    Given que inicio una nueva sesión
    When realizo varias operaciones en la sesión
    And cambio a una sesión diferente
    Then el historial debería ser independiente por sesión

  @api @concurrent
  Scenario: Operaciones concurrentes
    When envío múltiples requests simultáneos
    Then todos los requests deberían completarse exitosamente
    And los resultados deberían ser correctos

  Scenario Outline: Validar todas las operaciones básicas
    When envío POST a "/api/calculate" con:
      | operation   | a   | b   |
      | <operation> | <a> | <b> |
    Then debería recibir status code 200
    And el resultado debería ser <resultado>

    Examples:
      | operation | a  | b  | resultado |
      | add       | 1  | 1  | 2         |
      | subtract  | 5  | 2  | 3         |
      | multiply  | 3  | 4  | 12        |
      | divide    | 8  | 2  | 4         |
      | add       | 0  | 0  | 0         |
      | subtract  | 0  | 5  | -5        |
