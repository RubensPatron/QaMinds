# language: es
# Ejemplo de Gherkin en español (Behave soporta ``# language: es``).

Característica: Calculadora
  Como estudiante del módulo 04
  Quiero operar con una calculadora acumulativa
  Para practicar BDD con Behave

  Antecedentes:
    Dado que la calculadora está en 0

  Escenario: Suma básica
    Cuando sumo 3
    Y sumo 4
    Entonces el resultado es 7

  Escenario: Resta
    Cuando sumo 10
    Y resto 4
    Entonces el resultado es 6

  Esquema del escenario: Operaciones encadenadas
    Cuando sumo <a>
    Y multiplico por <b>
    Entonces el resultado es <r>

    Ejemplos:
      | a | b | r  |
      | 2 | 3 | 6  |
      | 5 | 2 | 10 |
      | 7 | 0 | 0  |

  Escenario: División por cero produce error
    Cuando sumo 10
    Y divido por 0
    Entonces se lanzó ValueError
