"""Checks declarativos del Módulo 01: Python Básico.

Este archivo es consumido por el paquete `evaluador/` desde la raíz del
curso. Cada `Check` evalúa una competencia puntual del módulo y provee
una pista (`hint`) que se muestra al estudiante cuando falla.

Ejecución manual:

    python -m evaluador 01-python-basico
"""

from __future__ import annotations

import tempfile
from pathlib import Path

from evaluador import Category, Check
from evaluador.helpers import (
    assert_attr,
    assert_close,
    assert_equal,
    assert_raises,
    load_exercise,
)

# ---------------------------------------------------------------------------
# Constantes del módulo: el directorio que contiene este checks.py es el
# propio módulo, lo cual permite que cada check ubique sus ejercicios con
# rutas relativas robustas (sin depender del cwd).
# ---------------------------------------------------------------------------

MODULO_DIR = Path(__file__).resolve().parent


# ---------------------------------------------------------------------------
# E0x — Existencia de archivos del módulo.
# ---------------------------------------------------------------------------


def _archivo_existe(nombre: str) -> None:
    """Lanza AssertionError si el archivo {arg} no existe en el modulo."""
    ruta = MODULO_DIR / nombre
    if not ruta.exists():
        raise AssertionError(f"Falta {nombre} en {MODULO_DIR.name}")


_ARCHIVOS_ESPERADOS = [
    ("README.md", "existencia.readme"),
    ("ejercicio_calculadora.py", "existencia.calculadora"),
    ("ejercicio_tareas.py", "existencia.tareas"),
    ("ejercicio_texto.py", "existencia.texto"),
    ("ejercicio_biblioteca.py", "existencia.biblioteca"),
    ("quiz.py", "existencia.quiz"),
]


# ---------------------------------------------------------------------------
# C01 — Calculadora (ejercicio_calculadora.py)
# ---------------------------------------------------------------------------


def _calc():
    """Carga el modulo de la calculadora (lazy import)."""
    return load_exercise(MODULO_DIR / "ejercicio_calculadora.py", alias="calc_m01")


def _check_calc_sumar() -> None:
    """Verifica que calc sumar cumple lo esperado."""
    mod = _calc()
    fn = assert_attr(mod, "sumar")
    assert_equal(fn(5, 3), 8, "5 + 3")
    assert_equal(fn(-2, 7), 5, "negativo + positivo")
    assert_equal(fn(0, 0), 0, "0 + 0")


def _check_calc_restar() -> None:
    """Verifica que calc restar cumple lo esperado."""
    mod = _calc()
    fn = assert_attr(mod, "restar")
    assert_equal(fn(10, 4), 6)
    assert_equal(fn(4, 10), -6, "resultado negativo")


def _check_calc_multiplicar() -> None:
    """Verifica que calc multiplicar cumple lo esperado."""
    mod = _calc()
    fn = assert_attr(mod, "multiplicar")
    assert_equal(fn(4, 5), 20)
    assert_equal(fn(-3, 2), -6)
    assert_equal(fn(0, 100), 0, "cero absorbente")


def _check_calc_dividir() -> None:
    """Verifica que calc dividir cumple lo esperado."""
    mod = _calc()
    fn = assert_attr(mod, "dividir")
    assert_close(fn(10, 2), 5.0)
    assert_close(fn(1, 3), 1 / 3, tolerancia=1e-9)


def _check_calc_division_por_cero() -> None:
    """Verifica que calc division por cero cumple lo esperado."""
    mod = _calc()
    fn = assert_attr(mod, "dividir")
    assert_raises(fn, ValueError, 5, 0)


# ---------------------------------------------------------------------------
# C02 — Gestor de tareas (ejercicio_tareas.py)
# ---------------------------------------------------------------------------


def _tareas():
    """Helper privado: Tareas."""
    return load_exercise(MODULO_DIR / "ejercicio_tareas.py", alias="tareas_m01")


def _check_tareas_clase_tarea() -> None:
    """Verifica que tareas clase tarea cumple lo esperado."""
    mod = _tareas()
    Tarea = assert_attr(mod, "Tarea")
    t = Tarea("Comprar pan", "Ir a la panadería")
    assert_equal(t.titulo, "Comprar pan")
    assert hasattr(t, "id"), "Tarea debería generar un id"
    assert hasattr(t, "completada"), "Tarea debería tener flag `completada`"


def _check_tareas_completar() -> None:
    """Verifica que tareas completar cumple lo esperado."""
    mod = _tareas()
    Tarea = assert_attr(mod, "Tarea")
    t = Tarea("X")
    assert t.completada is False, "tarea nace sin completar"
    t.completar()
    assert t.completada is True, "después de completar() debe quedar en True"


def _check_tareas_gestor_agregar() -> None:
    """Verifica que tareas gestor agregar cumple lo esperado."""
    mod = _tareas()
    Gestor = assert_attr(mod, "GestorTareas")
    with tempfile.TemporaryDirectory() as tmp:
        archivo = str(Path(tmp) / "tareas.json")
        g = Gestor(archivo)
        g.tareas = []  # reset por si cargo algo
        g.agregar_tarea("Comprar leche", "", "alta")
        assert_equal(len(g.tareas), 1, "debe haber 1 tarea")


def _check_tareas_validacion_prioridad() -> None:
    """Verifica que tareas validacion prioridad cumple lo esperado."""
    mod = _tareas()
    Gestor = assert_attr(mod, "GestorTareas")
    with tempfile.TemporaryDirectory() as tmp:
        archivo = str(Path(tmp) / "tareas.json")
        g = Gestor(archivo)
        g.tareas = []
        assert_raises(g.agregar_tarea, ValueError, "Foo", "", "urgente")


# ---------------------------------------------------------------------------
# C03 — Analizador de texto (ejercicio_texto.py)
# ---------------------------------------------------------------------------


def _texto():
    """Helper privado: Texto."""
    return load_exercise(MODULO_DIR / "ejercicio_texto.py", alias="texto_m01")


def _check_texto_limpiar() -> None:
    """Verifica que texto limpiar cumple lo esperado."""
    mod = _texto()
    Analizador = assert_attr(mod, "AnalizadorTexto")
    a = Analizador()
    limpio = a.limpiar_texto("¡Hola, MUNDO!")
    assert isinstance(limpio, str), "limpiar_texto debe devolver str"
    assert_equal(limpio.lower(), limpio, "el resultado debería estar en minúsculas")
    assert "," not in limpio, "debería remover signos de puntuación"


def _check_texto_contar_palabras() -> None:
    """Verifica que texto contar palabras cumple lo esperado."""
    mod = _texto()
    Analizador = assert_attr(mod, "AnalizadorTexto")
    a = Analizador()
    res = a.contar_palabras("Python Python Python programa programa")
    assert isinstance(res, dict), "contar_palabras debería retornar un dict"
    assert_equal(res.get("python"), 3, "contar 'python' 3 veces")
    assert_equal(res.get("programa"), 2, "contar 'programa' 2 veces")


def _check_texto_legibilidad() -> None:
    """Verifica que texto legibilidad cumple lo esperado."""
    mod = _texto()
    Analizador = assert_attr(mod, "AnalizadorTexto")
    a = Analizador()
    metricas = a.analizar_legibilidad("Hola mundo. Esto es Python. Aprendemos juntos.")
    assert isinstance(metricas, dict), "analizar_legibilidad debería devolver dict"
    assert (
        len(metricas) >= 2
    ), f"metricas debería tener al menos 2 claves, tiene {list(metricas)}"
    # Al menos una métrica debería ser numérica.
    assert any(
        isinstance(v, (int, float)) for v in metricas.values()
    ), "al menos una métrica debe ser numérica"


# ---------------------------------------------------------------------------
# C04 — Sistema de biblioteca (ejercicio_biblioteca.py)
# ---------------------------------------------------------------------------


def _biblioteca():
    """Helper privado: Biblioteca."""
    return load_exercise(MODULO_DIR / "ejercicio_biblioteca.py", alias="biblioteca_m01")


def _check_biblioteca_crear_libro() -> None:
    """Verifica que biblioteca crear libro cumple lo esperado."""
    mod = _biblioteca()
    Libro = assert_attr(mod, "Libro")
    libro = Libro("978-0-000-00000-0", "Test", "Autor")
    assert_equal(libro.titulo, "Test")
    assert_equal(libro.autor, "Autor")


def _check_biblioteca_prestar_devolver() -> None:
    """Verifica que biblioteca prestar devolver cumple lo esperado."""
    mod = _biblioteca()
    Libro = assert_attr(mod, "Libro")
    libro = Libro("978-0-000-00000-0", "Test", "Autor")
    libro.prestar()
    libro.devolver()
    # No aserto un estado específico porque puede variar, pero sí
    # que no levante excepción y exista el método.


def _check_biblioteca_sistema() -> None:
    """Verifica que biblioteca sistema cumple lo esperado."""
    mod = _biblioteca()
    Sistema = assert_attr(mod, "SistemaBiblioteca")
    with tempfile.TemporaryDirectory() as tmp:
        archivo = str(Path(tmp) / "biblio.json")
        Sistema(archivo)  # smoke test: se instancia sin error


# ---------------------------------------------------------------------------
# C05 — Quiz interactivo (quiz.py)
# ---------------------------------------------------------------------------


def _quiz():
    """Helper privado: Quiz."""
    return load_exercise(MODULO_DIR / "quiz.py", alias="quiz_m01")


def _check_quiz_banco() -> None:
    """Verifica que quiz banco cumple lo esperado."""
    mod = _quiz()
    Quiz = assert_attr(mod, "QuizPython")
    with tempfile.TemporaryDirectory() as tmp:
        historial = str(Path(tmp) / "hist.json")
        q = Quiz(historial)
        assert hasattr(q, "banco_preguntas"), "debe exponer `banco_preguntas`"
        n = len(q.banco_preguntas.preguntas)
        assert n > 0, f"el banco debería tener preguntas, tiene {n}"


# ---------------------------------------------------------------------------
# Lista final exportada que consume el runner del evaluador.
# ---------------------------------------------------------------------------

CHECKS: list[Check] = (
    [
        Check(
            id=cid,
            title=f"Existe {nombre}",
            fn=(lambda n=nombre: _archivo_existe(n)),
            category=Category.EXISTENCIA,
            weight=1,
            competencias=["estructura-modulo"],
            hint=f"Crea el archivo `{nombre}` en el módulo 01.",
        )
        for nombre, cid in _ARCHIVOS_ESPERADOS
    ]
    + [
        Check(
            id="calc.sumar",
            title="Calculadora: sumar() con casos normales y negativos",
            fn=_check_calc_sumar,
            category=Category.FUNCIONALIDAD,
            weight=2,
            competencias=["funciones", "operadores"],
            hint="Revisa que `sumar(a, b)` devuelva `a + b` y funcione con negativos.",
        ),
        Check(
            id="calc.restar",
            title="Calculadora: restar() incluyendo resultado negativo",
            fn=_check_calc_restar,
            category=Category.FUNCIONALIDAD,
            weight=2,
            competencias=["funciones"],
            hint="`restar(a, b)` debe devolver `a - b` y manejar `b > a`.",
        ),
        Check(
            id="calc.multiplicar",
            title="Calculadora: multiplicar() con cero y negativos",
            fn=_check_calc_multiplicar,
            category=Category.FUNCIONALIDAD,
            weight=2,
            competencias=["funciones"],
            hint="`multiplicar(a, b)` debe respetar signos y el cero absorbente.",
        ),
        Check(
            id="calc.dividir",
            title="Calculadora: dividir() con precisión de flotantes",
            fn=_check_calc_dividir,
            category=Category.FUNCIONALIDAD,
            weight=2,
            competencias=["funciones", "numeros-float"],
            hint="`dividir(a, b)` debe devolver float. Usa `a / b`.",
        ),
        Check(
            id="calc.division_por_cero",
            title="Calculadora: dividir(5, 0) lanza ValueError",
            fn=_check_calc_division_por_cero,
            category=Category.EDGE,
            weight=3,
            competencias=["manejo-errores"],
            hint=(
                "Cuando el divisor es 0, tu función debe lanzar `ValueError` "
                "en vez de dejar que Python lance `ZeroDivisionError`."
            ),
        ),
    ]
    + [
        Check(
            id="tareas.clase_tarea",
            title="Tareas: clase Tarea con id, título y completada",
            fn=_check_tareas_clase_tarea,
            category=Category.FUNCIONALIDAD,
            weight=2,
            competencias=["oop-basica"],
            hint="La clase `Tarea` debe exponer al menos `titulo`, `id`, `completada`.",
        ),
        Check(
            id="tareas.completar",
            title="Tareas: método completar() marca la tarea",
            fn=_check_tareas_completar,
            category=Category.FUNCIONALIDAD,
            weight=2,
            competencias=["oop-basica", "estado-mutable"],
            hint="`Tarea.completar()` debe cambiar `self.completada` a True.",
        ),
        Check(
            id="tareas.gestor_agregar",
            title="Tareas: GestorTareas.agregar_tarea() persiste",
            fn=_check_tareas_gestor_agregar,
            category=Category.FUNCIONALIDAD,
            weight=2,
            competencias=["oop-basica", "archivos"],
            hint="Al agregar una tarea, debe aparecer en `gestor.tareas`.",
        ),
        Check(
            id="tareas.valida_prioridad",
            title="Tareas: prioridad inválida lanza ValueError",
            fn=_check_tareas_validacion_prioridad,
            category=Category.EDGE,
            weight=2,
            competencias=["manejo-errores", "validacion-entrada"],
            hint=(
                "`agregar_tarea(..., prioridad='urgente')` debe lanzar "
                "`ValueError` (solo valen 'alta', 'normal', 'baja')."
            ),
        ),
    ]
    + [
        Check(
            id="texto.limpiar",
            title="Texto: limpiar_texto() normaliza mayúsculas y puntuación",
            fn=_check_texto_limpiar,
            category=Category.FUNCIONALIDAD,
            weight=2,
            competencias=["strings", "normalizacion"],
            hint="`limpiar_texto` debería `.lower()` y remover puntuación.",
        ),
        Check(
            id="texto.contar_palabras",
            title="Texto: contar_palabras() devuelve dict de frecuencias",
            fn=_check_texto_contar_palabras,
            category=Category.FUNCIONALIDAD,
            weight=3,
            competencias=["strings", "diccionarios", "collections.Counter"],
            hint=(
                "Debe devolver un `dict[str, int]` con la frecuencia de cada "
                "palabra (ignorando stopwords y palabras cortas)."
            ),
        ),
        Check(
            id="texto.legibilidad",
            title="Texto: analizar_legibilidad() devuelve métricas numéricas",
            fn=_check_texto_legibilidad,
            category=Category.FUNCIONALIDAD,
            weight=2,
            competencias=["strings", "metricas"],
            hint=(
                "`analizar_legibilidad` debe devolver un dict con ≥ 2 métricas "
                "(p. ej. `palabras_por_oracion`, `nivel_legibilidad`)."
            ),
        ),
    ]
    + [
        Check(
            id="biblioteca.crear_libro",
            title="Biblioteca: crear Libro con ISBN, título y autor",
            fn=_check_biblioteca_crear_libro,
            category=Category.FUNCIONALIDAD,
            weight=2,
            competencias=["oop-basica"],
            hint="`Libro(isbn, titulo, autor)` debe exponer `titulo` y `autor`.",
        ),
        Check(
            id="biblioteca.prestar_devolver",
            title="Biblioteca: Libro.prestar()/devolver() no fallan",
            fn=_check_biblioteca_prestar_devolver,
            category=Category.FUNCIONALIDAD,
            weight=2,
            competencias=["oop-basica", "estado-mutable"],
            hint="El libro debe poder prestarse y devolverse sin excepciones.",
        ),
        Check(
            id="biblioteca.sistema",
            title="Biblioteca: SistemaBiblioteca se instancia con archivo",
            fn=_check_biblioteca_sistema,
            category=Category.EXISTENCIA,
            weight=1,
            competencias=["oop-basica", "archivos"],
            hint="`SistemaBiblioteca(ruta)` debe inicializar sin error.",
        ),
    ]
    + [
        Check(
            id="quiz.banco",
            title="Quiz: QuizPython carga un banco de preguntas no vacío",
            fn=_check_quiz_banco,
            category=Category.FUNCIONALIDAD,
            weight=2,
            competencias=["oop-basica", "json"],
            hint="`QuizPython(historial).banco_preguntas.preguntas` debe tener N>0.",
        ),
    ]
)
