# mi-paquete-solucion

Paquete de referencia del **Módulo 03: pip y paquetes**. Muestra la
estructura mínima de un paquete Python instalable con `pyproject.toml`.

## Estructura

```text
mi_paquete_solucion/
├── pyproject.toml           ← metadata + build-system
├── README.md
├── src/
│   └── mi_paquete/
│       ├── __init__.py      ← exporta la API pública
│       ├── core.py          ← lógica del paquete
│       └── cli.py           ← entry point `mi-paquete`
└── tests/
    └── test_core.py
```

## Instalación en modo editable

```bash
cd 03-pip-y-paquetes/soluciones/mi_paquete_solucion
pip install -e ".[dev]"
mi-paquete --help
pytest
```

## Build + publicación (dry-run)

```bash
python -m build                       # genera dist/*.whl y dist/*.tar.gz
twine check dist/*                    # valida metadata
# twine upload --repository testpypi dist/*   # subir a TestPyPI
```

## Decisiones de diseño

1. **`src/` layout** (no `flat`): evita que pytest importe el código
   sin instalarlo, lo cual fuerza a ejecutar los tests contra el
   paquete *instalado* y no contra el árbol de fuentes.
2. **`dependencies = []`**: este paquete didáctico no necesita deps;
   así vemos cómo se declaran cuando sí las hay.
3. **`[project.scripts]`**: entry point vía `setuptools` para que
   `pip install` cree el comando `mi-paquete` en el PATH.
4. **`requires-python = ">=3.12"`**: pin mínimo alineado con el curso.
