"""Tests del paquete de referencia. Ejecutar: ``pytest`` desde el dir del paquete."""

import pytest
from mi_paquete import VERSION, saludar


def test_version_es_semver() -> None:
    partes = VERSION.split(".")
    assert len(partes) == 3
    assert all(p.isdigit() for p in partes)


def test_saludo_default() -> None:
    assert saludar("Ada") == "Hola, Ada!"


def test_saludo_entusiasta() -> None:
    assert saludar("Ada", entusiasmo=3) == "Hola, Ada!!!"


def test_saludo_sin_entusiasmo() -> None:
    assert saludar("Ada", entusiasmo=0) == "Hola, Ada"


def test_saludo_strip() -> None:
    assert saludar("  Ada  ") == "Hola, Ada!"


def test_saludo_nombre_vacio() -> None:
    with pytest.raises(ValueError, match="nombre"):
        saludar("")


def test_saludo_nombre_solo_espacios() -> None:
    with pytest.raises(ValueError):
        saludar("   ")


def test_saludo_entusiasmo_negativo() -> None:
    with pytest.raises(ValueError, match="entusiasmo"):
        saludar("Ada", entusiasmo=-1)
