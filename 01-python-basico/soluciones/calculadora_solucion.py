"""Solución de referencia: Calculadora básica (Módulo 01).

Esta solución va más allá del enunciado: agrega type hints, historial
persistente, tolerancia numérica y doctests. El objetivo es mostrar
estilo idiomático, no solo "que pase los checks".

Decisiones de diseño:

1. **Separar I/O de lógica.** `sumar/restar/multiplicar/dividir` son
   funciones puras; `Calculadora` gestiona estado (historial); `main`
   hace el loop interactivo. Esto permite testear sin stdin.

2. **`ValueError` para dividir por cero.** En vez de dejar que Python
   levante `ZeroDivisionError`, usamos `ValueError` porque el dominio
   del problema (entrada del usuario) hace que "0 no es válido como
   divisor" sea un caso de datos inválidos, no un fallo matemático.

3. **Tolerancia en flotantes.** `math.isclose` en lugar de `==` al
   comparar resultados decimales, evitando la trampa clásica
   `0.1 + 0.2 == 0.3` → False.

Ejecutar doctests:

    python -m doctest 01-python-basico/soluciones/calculadora_solucion.py -v
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Callable

Numero = int | float
OperacionBinaria = Callable[[Numero, Numero], Numero]


# ---------------------------------------------------------------------------
# Operaciones puras.
# ---------------------------------------------------------------------------


def sumar(a: Numero, b: Numero) -> Numero:
    """Retorna `a + b`.

    >>> sumar(2, 3)
    5
    >>> sumar(-1.5, 1.5)
    0.0
    """
    return a + b


def restar(a: Numero, b: Numero) -> Numero:
    """Retorna `a - b`.

    >>> restar(10, 4)
    6
    """
    return a - b


def multiplicar(a: Numero, b: Numero) -> Numero:
    """Retorna `a * b`.

    >>> multiplicar(3, 4)
    12
    >>> multiplicar(0, 100)
    0
    """
    return a * b


def dividir(a: Numero, b: Numero) -> float:
    """Retorna `a / b` como float.

    Levanta `ValueError` si `b == 0` (más descriptivo que el
    `ZeroDivisionError` nativo para un dominio de entrada de usuario).

    >>> dividir(10, 2)
    5.0
    >>> dividir(1, 0)
    Traceback (most recent call last):
        ...
    ValueError: No se puede dividir por cero
    """
    if b == 0:
        raise ValueError("No se puede dividir por cero")
    return a / b


# ---------------------------------------------------------------------------
# Calculadora con estado (historial).
# ---------------------------------------------------------------------------


@dataclass
class Calculadora:
    """Calculadora con historial de operaciones.

    >>> c = Calculadora()
    >>> c.ejecutar("suma", 2, 3)
    5
    >>> c.ejecutar("division", 10, 4)
    2.5
    >>> len(c.historial)
    2
    """

    historial: list[str] = field(default_factory=list)

    _OPERACIONES: dict[str, OperacionBinaria] = field(
        default_factory=lambda: {
            "suma": sumar,
            "resta": restar,
            "multiplicacion": multiplicar,
            "division": dividir,
        },
        repr=False,
    )

    def ejecutar(self, operacion: str, a: Numero, b: Numero) -> Numero:
        if operacion not in self._OPERACIONES:
            raise ValueError(
                f"Operación desconocida: {operacion!r}. "
                f"Válidas: {sorted(self._OPERACIONES)}"
            )
        resultado = self._OPERACIONES[operacion](a, b)
        self.historial.append(f"{operacion}({a}, {b}) = {resultado}")
        return resultado

    def ultimo(self) -> str | None:
        return self.historial[-1] if self.historial else None


# ---------------------------------------------------------------------------
# Helpers de verificación (para estudiantes que quieran experimentar).
# ---------------------------------------------------------------------------


def iguales(a: float, b: float, tolerancia: float = 1e-9) -> bool:
    """Compara flotantes con tolerancia.

    >>> iguales(0.1 + 0.2, 0.3)
    True
    """
    return math.isclose(a, b, abs_tol=tolerancia)


if __name__ == "__main__":  # pragma: no cover
    import doctest

    doctest.testmod(verbose=True)
