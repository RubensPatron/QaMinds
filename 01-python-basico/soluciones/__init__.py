"""Soluciones de referencia del Módulo 01.

Cada archivo `*_solucion.py` en esta carpeta contiene una implementación
idiomática y anotada con decisiones de diseño. No son la única forma
correcta; son un **oráculo** para cuando algo no cuadra y quieres
comparar.

Archivos disponibles:

- `calculadora_solucion.py` — operaciones puras + clase con historial,
  tolerancia en flotantes (math.isclose), doctests.
- `tareas_solucion.py` — Enum para prioridad, uuid para id, persistencia
  opt-in (memoria vs. JSON), serialización explícita.
- `texto_solucion.py` — unicodedata para acentos, Counter para
  frecuencias, regex unicode-aware, stopwords configurables.

Cómo correrlas:

    python 01-python-basico/soluciones/calculadora_solucion.py
    python -m doctest 01-python-basico/soluciones/texto_solucion.py -v

Cómo importarlas (por ejemplo, para explorar en REPL):

    >>> import sys; sys.path.insert(0, '01-python-basico/soluciones')
    >>> from calculadora_solucion import Calculadora
    >>> Calculadora().ejecutar('suma', 2, 3)
    5

Consulta estas soluciones SOLO después de haber intentado resolver el
ejercicio por tu cuenta. El valor pedagógico está en el proceso, no en
leer el resultado.
"""
