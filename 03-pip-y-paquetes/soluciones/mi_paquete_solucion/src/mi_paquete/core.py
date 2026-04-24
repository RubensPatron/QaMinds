"""Lógica de dominio del paquete de ejemplo."""

from __future__ import annotations

VERSION = "1.0.0"


def saludar(nombre: str, *, entusiasmo: int = 1) -> str:
    """Retorna un saludo personalizado.

    Parameters
    ----------
    nombre:
        Nombre de la persona. No puede ser vacío ni solo espacios.
    entusiasmo:
        Número de signos de exclamación al final. Debe ser >= 0.

    Examples
    --------
    >>> saludar("Ada")
    'Hola, Ada!'
    >>> saludar("Ada", entusiasmo=3)
    'Hola, Ada!!!'
    """
    if not nombre or not nombre.strip():
        raise ValueError("nombre no puede ser vacío")
    if entusiasmo < 0:
        raise ValueError("entusiasmo debe ser >= 0")
    return f"Hola, {nombre.strip()}{'!' * entusiasmo}"
