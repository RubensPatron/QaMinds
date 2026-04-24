"""Step definitions para ``calculadora.feature``.

Patrón típico:

- ``Given`` / ``Dado``: preparar estado (``context.calc``).
- ``When``  / ``Cuando``: ejecutar operación; capturar excepciones en
  ``context.error`` en lugar de dejar que Behave rompa.
- ``Then``  / ``Entonces``: aserciones.
"""

from __future__ import annotations

from behave import given, then, when  # type: ignore[import-not-found]
from calculadora import Calculadora


@given("que la calculadora está en 0")
def _inicializar(context):  # type: ignore[no-untyped-def]
    context.calc = Calculadora()


@when("sumo {n:g}")
def _sumar(context, n):  # type: ignore[no-untyped-def]
    context.calc.sumar(n)


@when("resto {n:g}")
def _restar(context, n):  # type: ignore[no-untyped-def]
    context.calc.restar(n)


@when("multiplico por {n:g}")
def _multiplicar(context, n):  # type: ignore[no-untyped-def]
    context.calc.multiplicar(n)


@when("divido por {n:g}")
def _dividir(context, n):  # type: ignore[no-untyped-def]
    try:
        context.calc.dividir(n)
    except ValueError as exc:
        context.error = exc


@then("el resultado es {esperado:g}")
def _resultado_es(context, esperado):  # type: ignore[no-untyped-def]
    assert (
        context.calc.resultado == esperado
    ), f"esperado {esperado}, obtenido {context.calc.resultado}"


@then("se lanzó ValueError")
def _hubo_error(context):  # type: ignore[no-untyped-def]
    assert isinstance(context.error, ValueError), f"no hubo ValueError: {context.error}"
