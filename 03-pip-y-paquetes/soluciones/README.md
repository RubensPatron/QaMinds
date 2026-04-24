# Soluciones del Módulo 03: pip y paquetes

📄 **Paquete de referencia completo e instalable**:
[`mi_paquete_solucion/`](mi_paquete_solucion/) — incluye `pyproject.toml`,
`src/mi_paquete/`, tests y entry point CLI.

## 🎯 Checklist

- [ ] `pip install -r requirements.txt` funciona en un venv limpio
- [ ] Sé diferenciar `requirements.txt` (ejecución) de
      `requirements-dev.txt` (testing/lint)
- [ ] Puedo construir un paquete instalable con `pyproject.toml`
- [ ] Entiendo semver (`>=1.2,<2.0`) y pines exactos (`==1.2.3`)

## 📄 Estructura mínima de un paquete

```text
mi_paquete/
├── pyproject.toml
├── src/
│   └── mi_paquete/
│       ├── __init__.py
│       └── calculator.py
└── tests/
    └── test_calculator.py
```

### `pyproject.toml` de referencia

```toml
[build-system]
requires = ["setuptools>=68", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "mi-paquete"
version = "0.1.0"
description = "Ejemplo de empaquetado para el curso"
requires-python = ">=3.12"
dependencies = [
    "requests>=2.31",
]

[project.optional-dependencies]
dev = [
    "pytest>=8.0",
    "pytest-cov>=4.1",
]

[tool.setuptools.packages.find]
where = ["src"]
```

### Instalar en modo editable (desarrollo)

```bash
pip install -e .              # instala apuntando al código fuente
pip install -e ".[dev]"       # + dependencias de dev
```

Beneficio: editas el código y no hace falta reinstalar.

## 🧮 `Calculator` como paquete de ejemplo

El ejercicio incluye la clase `Calculator` embebida en un string como
plantilla. Una implementación real en `src/mi_paquete/calculator.py`:

```python
"""Calculadora simple para demostrar empaquetado."""

from __future__ import annotations


class Calculator:
    def __init__(self) -> None:
        self.history: list[str] = []

    def add(self, a: float, b: float) -> float:
        resultado = a + b
        self.history.append(f"{a} + {b} = {resultado}")
        return resultado

    def divide(self, a: float, b: float) -> float:
        if b == 0:
            raise ValueError("No se puede dividir por cero")
        resultado = a / b
        self.history.append(f"{a} / {b} = {resultado}")
        return resultado
```

## 🗂️ Pinear dependencias: `pip freeze` vs `pip-compile`

- **`pip freeze > requirements.txt`** → instantánea del venv actual,
  incluye transitivas. Reproducible pero verbosa.
- **`pip-tools` (`pip-compile`)** → declara dependencias directas en
  `requirements.in`, genera `requirements.txt` con transitivas pineadas.
  Mejor mantenibilidad para proyectos serios.

## 🐛 Errores comunes

1. **`pip install paquete` sin venv** → contamina el sistema. Revisa
   con `which pip`.
2. **`ModuleNotFoundError` tras `pip install -e .`** → olvidaste la
   sección `[tool.setuptools.packages.find]` con `where = ["src"]`.
3. **Versiones flotantes (`paquete>=1`)** → rompe reproducibilidad.
   Pinea al menos el major.minor (`>=1.2,<2`).

## 📚 Para profundizar

- <https://packaging.python.org/en/latest/tutorials/packaging-projects/>
- `uv pip install` como reemplazo 10x más rápido
- `pipx` para instalar CLIs Python sin contaminar venvs
