"""Helpers ergonómicos para escribir checks con pocas líneas.

Cada helper importa de forma controlada un archivo de ejercicio y
lanza `AssertionError` con un mensaje claro si falla, de modo que el
runner del evaluador lo reporte como FAIL.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from types import ModuleType
from typing import Any, Callable


def load_exercise(path: str | Path, alias: str | None = None) -> ModuleType:
    """Importa un archivo `.py` como módulo aislado.

    Usa un nombre único basado en `alias` o el stem del archivo para
    evitar colisiones de nombres entre ejercicios del curso.
    """
    path = Path(path)
    if not path.exists():
        raise AssertionError(f"No existe el archivo {path}")
    nombre = f"__evaluador_{alias or path.stem}"
    if nombre in sys.modules:
        del sys.modules[nombre]
    spec = importlib.util.spec_from_file_location(nombre, path)
    if spec is None or spec.loader is None:
        raise AssertionError(f"No se pudo crear spec para {path}")
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except Exception as exc:  # noqa: BLE001
        raise AssertionError(f"Error importando {path.name}: {exc}") from exc
    return mod


def assert_attr(mod: ModuleType, nombre: str, tipo: type | None = None) -> Any:
    """Afirma que `mod` tenga `nombre`, opcionalmente del `tipo` dado."""
    if not hasattr(mod, nombre):
        raise AssertionError(
            f"{mod.__name__} no define `{nombre}`. "
            f"Declarado en {getattr(mod, '__file__', '?')}"
        )
    valor = getattr(mod, nombre)
    if tipo is not None and not isinstance(valor, tipo) and not _es_tipo(valor, tipo):
        raise AssertionError(
            f"`{nombre}` debería ser {tipo.__name__}, "
            f"pero es {type(valor).__name__}"
        )
    return valor


def _es_tipo(valor: Any, tipo: type) -> bool:
    # `isinstance` funciona para clases; para callables queremos `callable()`.
    if tipo is Callable:  # pragma: no cover
        return callable(valor)
    return False


def assert_raises(
    fn: Callable[..., Any],
    exc_type: type[BaseException],
    *args: Any,
    **kwargs: Any,
) -> None:
    """Afirma que `fn(*args, **kwargs)` levante `exc_type`."""
    try:
        fn(*args, **kwargs)
    except exc_type:
        return
    except Exception as otra:
        raise AssertionError(
            f"Se esperaba {exc_type.__name__} pero se lanzó "
            f"{type(otra).__name__}: {otra}"
        ) from otra
    raise AssertionError(
        f"Se esperaba {exc_type.__name__} pero la función terminó sin error"
    )


def assert_equal(obtenido: Any, esperado: Any, contexto: str = "") -> None:
    if obtenido != esperado:
        extra = f" ({contexto})" if contexto else ""
        raise AssertionError(
            f"Se esperaba {esperado!r} y se obtuvo {obtenido!r}{extra}"
        )


def assert_close(
    obtenido: float,
    esperado: float,
    tolerancia: float = 1e-9,
    contexto: str = "",
) -> None:
    if abs(obtenido - esperado) > tolerancia:
        extra = f" ({contexto})" if contexto else ""
        raise AssertionError(
            f"Se esperaba ≈{esperado} y se obtuvo {obtenido} "
            f"(|Δ|={abs(obtenido - esperado):g} > {tolerancia}){extra}"
        )
