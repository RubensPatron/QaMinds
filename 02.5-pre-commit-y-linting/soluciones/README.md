# Soluciones del Módulo 02.5: Pre-commit y Linting

📄 **Código de referencia** (pasa black+isort+flake8+pylint+bandit+mypy
sin warnings):
[`ejemplo_codigo_limpio.py`](ejemplo_codigo_limpio.py).

## 🎯 Instalación mínima funcional

```bash
pip install pre-commit
pre-commit install                   # engancha a .git/hooks/pre-commit
pre-commit run --all-files           # corre sobre todo el repo
pre-commit autoupdate                # actualiza versiones de hooks
```

## 📄 `.pre-commit-config.yaml` de referencia

Ver `configuraciones/.pre-commit-config.yaml` del módulo como punto
de partida. Al momento de escribir esto, las versiones estables
compatibles con Python 3.12+ son:

| Hook                 | Rev/Version | Propósito                          |
| -------------------- | ----------- | ---------------------------------- |
| `black`              | 23.9.1      | Formateo automático                |
| `isort`              | 5.13.2      | Orden de imports                   |
| `flake8`             | 7.1.1       | Estilo + errores lógicos           |
| `bandit`             | 1.7.10      | Seguridad (patrones inseguros)     |
| `pylint` (local)     | 3.3.1       | Lint profundo                      |
| `pre-commit-hooks`   | v4.5.0      | trim whitespace, EOF, merge-conflict |

Pinea versiones exactas: los "latest" rompen CI sin aviso.

## 🔧 Configuración por linter

### `.flake8`

```ini
[flake8]
max-line-length = 88          # mismo que black
extend-ignore = E203, W503    # compatibilidad con black
exclude = venv, __pycache__, .git, build, dist
per-file-ignores =
    __init__.py:F401          # reexports
    tests/*.py:F401,E501
```

⚠️ **Nunca declares la misma opción dos veces** (como pasó en el
material original con `import-order-style`). Python's `configparser`
lanza `DuplicateOptionError`.

### `pyproject.toml` (black + isort)

```toml
[tool.black]
line-length = 88
target-version = ["py312"]

[tool.isort]
profile = "black"             # resuelve conflictos black↔isort
line_length = 88
```

### `mypy.ini`

```ini
[mypy]
python_version = 3.12
warn_unused_ignores = True
disallow_untyped_defs = True  # empieza gradual: False, luego True
```

## 🐛 Errores comunes

1. **black vs isort pelean por quotes/imports** → usa
   `profile = "black"` en isort.
2. **flake8 marca E203** (whitespace before `:`) → black lo genera;
   agrega `E203` a `extend-ignore`.
3. **`pre-commit run` dice "unstaged changes"** → los hooks
   modificaron archivos. Haz `git add` y vuelve a commitear.
4. **Hooks re-descargan cada commit** → tu cache de pre-commit se
   corrompió. Borra `~/.cache/pre-commit/`.

## 📚 Para profundizar

- <https://pre-commit.com/hooks.html> — catálogo completo
- `ruff` como reemplazo rápido de flake8+isort+pyupgrade+...
