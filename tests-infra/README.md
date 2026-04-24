# Meta-tests del paquete `evaluador/`

Esta carpeta contiene los tests unitarios del **sistema de evaluación**
del curso. No son tests de los ejercicios — esos están en los
`checks.py` de cada módulo.

## Propósito

El paquete [`evaluador/`](../evaluador/) puntúa 120 puntos distribuidos
en 9 módulos. Cualquier regresión silenciosa ahí rompe toda la rúbrica.
Estos tests protegen contra eso.

## Estructura

| Archivo                         | Cubre                                                |
| ------------------------------- | ---------------------------------------------------- |
| `test_evaluador_core.py`        | `Check`, `CheckResult`, `ModuleReport` (score, %)    |
| `test_evaluador_runner.py`      | Clasificación PASS/FAIL/ERROR/SKIP, `SkipCheck`      |
| `test_evaluador_helpers.py`     | `load_exercise`, `assert_*` utilidades               |
| `test_evaluador_discovery.py`   | Orden canónico, `load_checks`, `MODULOS_CURSO`       |
| `test_evaluador_reporte.py`     | `progreso.json` (schema, UTF-8), prints smoke        |
| `test_evaluador_cli.py`         | `python -m evaluador` (códigos de salida, flags)     |

Total: **53 tests**, ejecución < 1 s.

## Cómo correrlos

```bash
# Todos
python -m pytest tests/ -q

# Solo uno
python -m pytest tests/test_evaluador_core.py -v

# Con coverage
python -m pytest tests/ --cov=evaluador --cov-report=term-missing
```

## En CI

El job `test:evaluador` (stage `test`) los ejecuta antes de
`test:modules`. Si estos tests fallan, el job `test:modules` ni
siquiera se intenta — así queda claro en qué capa está el problema:

- Falla `test:evaluador` → bug en el paquete `evaluador/`.
- Falla solo `test:modules` → bug/regresión en un `checks.py` o en el
  código de ejercicio de algún módulo.

Ver [CI_CD_GUIDE.md](../CI_CD_GUIDE.md) y [RUBRICA.md](../RUBRICA.md).

## Agregar un test nuevo

Sigue el patrón de los archivos existentes: clases `TestXxx:` con
métodos `test_*` descriptivos en español. Usa `tmp_path` de pytest
para aislamiento de filesystem.
