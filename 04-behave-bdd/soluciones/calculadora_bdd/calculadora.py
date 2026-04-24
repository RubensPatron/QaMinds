"""Calculadora pura usada por los escenarios BDD del módulo 04."""

from __future__ import annotations


class Calculadora:
    """Calculadora acumulativa simple."""

    def __init__(self) -> None:
        self._resultado: float = 0.0

    @property
    def resultado(self) -> float:
        return self._resultado

    def reset(self) -> None:
        self._resultado = 0.0

    def sumar(self, n: float) -> float:
        self._resultado += n
        return self._resultado

    def restar(self, n: float) -> float:
        self._resultado -= n
        return self._resultado

    def multiplicar(self, n: float) -> float:
        self._resultado *= n
        return self._resultado

    def dividir(self, n: float) -> float:
        if n == 0:
            raise ValueError("No se puede dividir por cero")
        self._resultado /= n
        return self._resultado
