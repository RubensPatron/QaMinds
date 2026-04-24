"""Solución de referencia: Analizador de texto (Módulo 01).

Decisiones de diseño:

1. **`Counter` para frecuencias.** El ejercicio original itera y cuenta
   manualmente; `collections.Counter` es la herramienta estándar y
   también ofrece `most_common()` gratis.

2. **`re.findall` para tokenizar.** Extraer palabras con regex
   (`\\w+` unicode-aware) es más robusto que `str.split()` porque
   maneja puntuación adyacente correctamente (p. ej. "hola,mundo" →
   ["hola", "mundo"]).

3. **Stopwords configurables.** El ejercicio las tiene hard-coded; aquí
   viven como constante a nivel módulo para que se puedan extender o
   reemplazar para otros idiomas.

4. **Separar "limpiar" de "tokenizar".** `limpiar_texto()` produce una
   cadena normalizada; `tokenizar()` produce una lista de palabras.
   Esto permite reutilizar cada paso por separado.

Ejecutar doctests:

    python -m doctest 01-python-basico/soluciones/texto_solucion.py -v
"""

from __future__ import annotations

import re
import unicodedata
from collections import Counter
from dataclasses import dataclass

STOPWORDS_ES: frozenset[str] = frozenset(
    {
        "a",
        "al",
        "de",
        "del",
        "el",
        "en",
        "es",
        "la",
        "las",
        "los",
        "por",
        "que",
        "se",
        "un",
        "una",
        "y",
        "o",
        "con",
        "para",
        "su",
    }
)


def limpiar_texto(texto: str) -> str:
    """Normaliza: minúsculas + sin acentos + sin puntuación.

    >>> limpiar_texto("¡Hola, MÚNDO!")
    'hola mundo'
    """
    minusculas = texto.lower()
    # NFD separa letras de acentos; filtramos los diacríticos (categoría Mn).
    sin_acentos = "".join(
        c
        for c in unicodedata.normalize("NFD", minusculas)
        if unicodedata.category(c) != "Mn"
    )
    # Reemplaza cualquier cosa que no sea letra/dígito/espacio por espacio.
    solo_palabras = re.sub(r"[^\w\s]", " ", sin_acentos, flags=re.UNICODE)
    # Colapsa espacios múltiples.
    return re.sub(r"\s+", " ", solo_palabras).strip()


def tokenizar(texto: str, min_len: int = 3) -> list[str]:
    """Tokeniza aplicando `limpiar_texto` y filtrando stopwords/cortas.

    >>> tokenizar("El gato come pescado")
    ['gato', 'come', 'pescado']
    """
    limpio = limpiar_texto(texto)
    return [
        p
        for p in re.findall(r"\w+", limpio, flags=re.UNICODE)
        if len(p) >= min_len and p not in STOPWORDS_ES
    ]


@dataclass
class AnalizadorTexto:
    """Análisis de texto para estadísticas básicas.

    >>> a = AnalizadorTexto()
    >>> freqs = a.contar_palabras("Python Python Python programa programa")
    >>> freqs['python']
    3
    >>> freqs['programa']
    2
    """

    min_len: int = 3

    def contar_palabras(self, texto: str) -> dict[str, int]:
        return dict(Counter(tokenizar(texto, self.min_len)))

    def mas_frecuentes(self, texto: str, n: int = 5) -> list[tuple[str, int]]:
        """Las `n` palabras más frecuentes (descendente).

        >>> a = AnalizadorTexto()
        >>> a.mas_frecuentes("uno uno dos tres", n=2)
        [('uno', 2), ('dos', 1)]
        """
        return Counter(tokenizar(texto, self.min_len)).most_common(n)

    def analizar_legibilidad(self, texto: str) -> dict[str, float]:
        """Métricas básicas: palabras, oraciones, promedio de palabras por oración.

        >>> a = AnalizadorTexto()
        >>> m = a.analizar_legibilidad("Hola. Esto es Python. Aprendemos.")
        >>> m['num_oraciones']
        3
        >>> m['num_palabras'] > 0
        True
        """
        # Split por .!? consecutivos; filtra strings vacíos.
        oraciones = [o.strip() for o in re.split(r"[.!?]+", texto) if o.strip()]
        palabras = tokenizar(texto, min_len=1)
        num_pal = len(palabras)
        num_ora = max(len(oraciones), 1)
        return {
            "num_palabras": num_pal,
            "num_oraciones": len(oraciones),
            "palabras_por_oracion": num_pal / num_ora,
            "caracteres_por_palabra": (
                sum(len(p) for p in palabras) / num_pal if num_pal else 0.0
            ),
        }


if __name__ == "__main__":  # pragma: no cover
    import doctest

    doctest.testmod(verbose=True)
