# Soluciones del Módulo 04: Behave (BDD)

📄 **Ejemplo ejecutable end-to-end**:
[`calculadora_bdd/`](calculadora_bdd/) — feature file en Gherkin-español,
environment, steps y lógica. Corre con ``cd calculadora_bdd && behave``.

## 🎯 Estructura estándar

```text
04-behave-bdd/
├── features/
│   ├── calculadora.feature
│   ├── environment.py
│   └── steps/
│       └── calculadora_steps.py
└── behave.ini                # opcional: configuración
```

## 📄 `features/calculadora.feature`

```gherkin
# language: es
Característica: Calculadora simple
  Como usuario
  Quiero sumar dos números
  Para obtener el total

  Esquema del escenario: Operaciones aritméticas
    Dado el número <a>
    Y el número <b>
    Cuando ejecuto "<operacion>"
    Entonces el resultado es <esperado>

    Ejemplos:
      | a  | b  | operacion | esperado |
      | 2  | 3  | sumar     | 5        |
      | 10 | 4  | restar    | 6        |
      | 3  | 4  | multiplicar | 12     |
      | 10 | 2  | dividir   | 5        |
```

`# language: es` te permite escribir en español; sin él, usa las
keywords en inglés (`Feature`, `Scenario Outline`, `Examples`).

## 📄 `features/steps/calculadora_steps.py`

```python
from behave import given, when, then
from hamcrest import assert_that, equal_to, close_to

# Ejemplo: importa tu código real en vez de duplicarlo.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "01-python-basico"))
from ejercicio_calculadora import sumar, restar, multiplicar, dividir

_OPERACIONES = {
    "sumar": sumar,
    "restar": restar,
    "multiplicar": multiplicar,
    "dividir": dividir,
}


@given('el número {n:d}')
def paso_dado_numero(context, n):
    if not hasattr(context, "numeros"):
        context.numeros = []
    context.numeros.append(n)


@when('ejecuto "{operacion}"')
def paso_cuando_ejecuto(context, operacion):
    a, b = context.numeros
    context.resultado = _OPERACIONES[operacion](a, b)


@then('el resultado es {esperado:d}')
def paso_entonces_resultado(context, esperado):
    assert_that(context.resultado, close_to(esperado, 1e-9))
```

Notas:

- Usa `{var:d}` (int) o `{var:f}` (float) para parsear tipos en el paso.
- `assert_that` de `hamcrest` da mensajes de error más expresivos que
  `assert`, pero `assert` funciona igual.

## 📄 `features/environment.py` — hooks

```python
def before_all(context):
    """Se ejecuta una sola vez antes de todo."""
    context.config.setup_logging()


def before_scenario(context, scenario):
    """Resetea estado entre escenarios (evita fugas)."""
    context.numeros = []
    context.resultado = None


def after_scenario(context, scenario):
    if scenario.status == "failed":
        print(f"❌ Falló: {scenario.name}")
```

## 🧩 Data-driven con `Esquema del escenario`

- Cada fila de la tabla `Ejemplos` genera un escenario independiente
  con el reporte separado. Mejor que un loop en Python.
- Para datos desde CSV/JSON externos, cárgalos en `before_scenario` y
  deja que el feature itere con `Esquema del escenario`, o usa
  `@scenario.tags` para filtrar.

## 🏃 Ejecutar

```bash
cd 04-behave-bdd/
behave                              # todo
behave features/calculadora.feature # un feature
behave --tags=@smoke                # por tags
behave -f pretty                    # formato por defecto
behave -f json -o report.json       # reporte JSON
```

## 🐛 Errores comunes

1. **`Step definition not found`** → el string del paso no matchea.
   Ejecuta `behave --dry-run` y copia los stubs que imprime.
2. **Estado que se filtra entre escenarios** → faltó resetear en
   `before_scenario`. Evita variables globales.
3. **`NoSuchElementException` en tests de UI** → agrega esperas
   explícitas, nunca `time.sleep(n)`.

## 📚 Para profundizar

- <https://behave.readthedocs.io/>
- `pytest-bdd` como alternativa que integra con pytest
