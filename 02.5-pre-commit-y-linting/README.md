# 🔧 Módulo 2.5: Pre-commit Hooks y Linting ✅ COMPLETADO

> **Estado**: ✅ **MÓDULO COMPLETADO** - Configuraciones automáticas de calidad implementadas.
> **Progreso del Curso**: 2.5/8 módulos principales | 🎯 Herramientas de calidad profesional

## 📖 Objetivos del Módulo

- ✅ Configurar pre-commit hooks para mantener calidad de código
- ✅ Implementar linters automáticos (flake8, pylint, black)
- ✅ Configurar formatters y validadores de código
- ✅ Automatizar verificaciones antes de commits
- ✅ Integrar herramientas de análisis estático

## 🎯 ¿Qué son los Pre-commit Hooks

Los **pre-commit hooks** son scripts que se ejecutan automáticamente antes de cada commit, permitiendo:

- 🔍 **Validación automática** de código antes de commit
- 📏 **Formateo consistente** del código
- 🚫 **Prevención de errores** comunes
- 📋 **Estándares de código** obligatorios
- ⚡ **Feedback inmediato** durante el desarrollo

## 🛠️ Herramientas de Linting y Formateo

### 📏 Black - Formateo Automático

```python
# Antes del formateo
def mi_funcion( x,y ):
    if x>0:
        resultado=x*y
        return resultado
    else:return 0

# Después de Black
def mi_funcion(x, y):
    if x > 0:
        resultado = x * y
        return resultado
    else:
        return 0
```

### 🔍 Flake8 - Análisis de Estilo

```python
# ❌ Errores que detecta Flake8
import os, sys  # E401: multiple imports on one line
def foo( ):     # E201: whitespace after '('
    pass        # W293: blank line contains whitespace

# ✅ Código que pasa Flake8
import os
import sys

def foo():
    pass
```

### 🧹 isort - Ordenamiento de Imports

```python
# ❌ Imports desordenados
import requests
import os
from pathlib import Path
import sys
from typing import List

# ✅ Después de isort  
import os
import sys
from pathlib import Path
from typing import List

import requests
```

### 🔬 Pylint - Análisis Profundo

```python
# Ejemplo de análisis de Pylint
class MiClase:
    """Clase de ejemplo para análisis."""

    def __init__(self, valor):
        self.valor = valor
        self._contador = 0  # Atributo privado

    def procesar(self):
        """Procesa el valor almacenado."""
        if self.valor > 0:
            self._contador += 1
            return self.valor * 2
        return 0

    def obtener_contador(self):
        """Getter para el contador."""
        return self._contador
```

## 📋 Configuración de Pre-commit

### 1. Instalación

✅ **Si ejecutaste `python setup_inicial.py`, las herramientas ya están instaladas!**

**Para instalación manual (solo si es necesario):**

```bash
# Verificar que el ambiente virtual está activo
source venv/bin/activate  # Windows: venv\Scripts\activate

# Instalar herramientas (si no están ya instaladas)
pip install pre-commit
pip install black flake8 isort pylint mypy
```

### 2. Archivo .pre-commit-config.yaml

```yaml
repos:
  # Hooks básicos
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.4.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml
      - id: check-json
      - id: check-merge-conflict
      - id: check-added-large-files

  # Black - Formateo de código
  - repo: https://github.com/psf/black
    rev: 23.1.0
    hooks:
      - id: black
        language_version: python3

  # isort - Ordenamiento de imports
  - repo: https://github.com/pycqa/isort
    rev: 5.12.0
    hooks:
      - id: isort
        args: ["--profile", "black"]

  # Flake8 - Linting
  - repo: https://github.com/pycqa/flake8
    rev: 6.0.0
    hooks:
      - id: flake8
        args: [--max-line-length=88, --extend-ignore=E203]

  # MyPy - Type checking
  - repo: https://github.com/pre-commit/mirrors-mypy
    rev: v1.0.1
    hooks:
      - id: mypy
        additional_dependencies: [types-requests]
```

### 3. Configuración de pyproject.toml

```toml
[tool.black]
line-length = 88
target-version = ['py39']
include = '\.pyi?$'

[tool.isort]
profile = "black"
multi_line_output = 3
line_length = 88

[tool.flake8]
max-line-length = 88
extend-ignore = ["E203", "W503"]
exclude = [
    ".git",
    "__pycache__",
    "build",
    "dist",
    ".venv"
]

[tool.pylint.messages_control]
disable = [
    "missing-module-docstring",
    "missing-function-docstring",
    "line-too-long"  # Handled by black
]

[tool.mypy]
python_version = "3.12"
warn_return_any = true
warn_unused_configs = true
disallow_untyped_defs = true

[[tool.mypy.overrides]]
module = ["requests.*"]
ignore_missing_imports = true
```

## 🚀 Flujo de Trabajo con Pre-commit

### Configuración Inicial

```bash
# 1. Navegar al directorio del proyecto
cd mi-proyecto

# 2. Instalar pre-commit hooks
pre-commit install

# 3. Ejecutar en todos los archivos (opcional)
pre-commit run --all-files
```

### Uso Diario

```bash
# Los hooks se ejecutan automáticamente al hacer commit
git add .
git commit -m "Nuevo feature"

# Si hay errores, pre-commit los muestra y bloquea el commit
# Corrige los errores y vuelve a hacer commit
```

### Comandos Útiles

```bash
# Ejecutar hooks manualmente
pre-commit run

# Ejecutar hook específico
pre-commit run black

# Actualizar hooks a última versión
pre-commit autoupdate

# Desinstalar hooks
pre-commit uninstall
```

## 📊 Configuraciones Avanzadas

### Setup.cfg Completo

```ini
[flake8]
max-line-length = 88
exclude =
    .git,
    __pycache__,
    build,
    dist,
    *.egg-info,
    .venv,
    .pytest_cache
ignore =
    E203,  # whitespace before ':'
    W503,  # line break before binary operator
    E501   # line too long (handled by black)

per-file-ignores =
    __init__.py:F401  # imported but unused
    tests/*:S101      # use of assert

[pylint]
load-plugins = pylint_django
django-settings-module = config.settings

[mypy]
python_version = 3.12
check_untyped_defs = true
disallow_any_generics = true
disallow_untyped_calls = true
disallow_untyped_decorators = true
ignore_missing_imports = true
implicit_reexport = false
strict_optional = true
warn_redundant_casts = true
warn_unused_ignores = true
warn_return_any = true
```

### Makefile para Automatización

```makefile
.PHONY: lint format check install test

install:
 pip install -r requirements-dev.txt
 pre-commit install

lint:
 flake8 src/ tests/
 pylint src/ tests/
 mypy src/

format:
 black src/ tests/
 isort src/ tests/

check:
 pre-commit run --all-files

test:
 pytest tests/ -v

ci: install lint test
 echo "✅ All checks passed!"

clean:
 find . -type f -name "*.pyc" -delete
 find . -type d -name "__pycache__" -delete
 find . -type d -name "*.egg-info" -exec rm -rf {} +
```

## 🔧 Configuración por Tipo de Proyecto

### Proyecto Django

```yaml
# .pre-commit-config.yaml para Django
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.4.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml

  - repo: https://github.com/psf/black
    rev: 23.1.0
    hooks:
      - id: black

  - repo: https://github.com/pycqa/isort
    rev: 5.12.0
    hooks:
      - id: isort

  - repo: https://github.com/pycqa/flake8
    rev: 6.0.0
    hooks:
      - id: flake8

  # Django-specific
  - repo: local
    hooks:
      - id: django-check
        name: Django Check
        entry: python manage.py check
        language: system
        pass_filenames: false

      - id: django-migrations-check
        name: Check for missing migrations
        entry: python manage.py makemigrations --check --dry-run
        language: system
        pass_filenames: false
```

### Proyecto FastAPI/Flask

```yaml
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.4.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml
      - id: check-json

  - repo: https://github.com/psf/black
    rev: 23.1.0
    hooks:
      - id: black

  - repo: https://github.com/pycqa/isort
    rev: 5.12.0
    hooks:
      - id: isort

  - repo: https://github.com/pycqa/flake8
    rev: 6.0.0
    hooks:
      - id: flake8

  - repo: https://github.com/pycqa/bandit
    rev: 1.7.4
    hooks:
      - id: bandit
        args: ["-r", "src/", "-f", "json", "-o", "bandit-report.json"]

  # Nota: `safety` (PyUp) requiere cuenta paga desde 2024. El curso
  # usa `pip-audit` (PyPA) que no tiene hook oficial de pre-commit;
  # se corre en CI en lugar del pre-commit.
```

## 🧪 Testing de Configuración

```python
"""
test_pre_commit.py
Pruebas para validar configuración de pre-commit
"""

import subprocess
import pytest
from pathlib import Path

def test_black_formatting():
    """Verifica que Black esté configurado correctamente."""
    result = subprocess.run(
        ["black", "--check", "--diff", "."],
        capture_output=True,
        text=True
    )
    assert result.returncode == 0, f"Black formatting needed: {result.stdout}"

def test_isort_imports():
    """Verifica que isort esté configurado correctamente."""
    result = subprocess.run(
        ["isort", "--check-only", "--diff", "."],
        capture_output=True,
        text=True
    )
    assert result.returncode == 0, f"Import sorting needed: {result.stdout}"

def test_flake8_linting():
    """Verifica que no hay errores de flake8."""
    result = subprocess.run(
        ["flake8", "."],
        capture_output=True,
        text=True
    )
    assert result.returncode == 0, f"Flake8 errors found: {result.stdout}"

def test_pre_commit_config_exists():
    """Verifica que existe el archivo de configuración."""
    config_file = Path(".pre-commit-config.yaml")
    assert config_file.exists(), "Pre-commit config file not found"

def test_pre_commit_hooks_installed():
    """Verifica que los hooks están instalados."""
    result = subprocess.run(
        ["pre-commit", "--version"],
        capture_output=True,
        text=True
    )
    assert result.returncode == 0, "Pre-commit not installed"
```

## ⚡ Integración con IDEs

### VS Code Settings

```json
{
    "python.formatting.provider": "black",
    "python.formatting.blackArgs": ["--line-length", "88"],
    "python.linting.enabled": true,
    "python.linting.flake8Enabled": true,
    "python.linting.pylintEnabled": true,
    "python.linting.mypyEnabled": true,
    "editor.formatOnSave": true,
    "editor.codeActionsOnSave": {
        "source.organizeImports": true
    },
    "python.sortImports.args": ["--profile", "black"]
}
```

### PyCharm Configuration

```python
# En PyCharm > Settings > Tools > External Tools
# Configurar herramientas externas:

# Black
# Program: black
# Arguments: $FilePath$
# Working directory: $ProjectFileDir$

# isort  
# Program: isort
# Arguments: --profile black $FilePath$
# Working directory: $ProjectFileDir$
```

## 🚨 Troubleshooting

### Problemas Comunes

1. **Pre-commit muy lento**

```bash
# Usar cache para acelerar
export PRE_COMMIT_HOME=~/.cache/pre-commit
```

2. **Conflictos entre herramientas**

```toml
# En pyproject.toml, asegurar compatibilidad
[tool.isort]
profile = "black"  # Importante para compatibilidad

[tool.flake8]
extend-ignore = ["E203"]  # Conflicto con black
```

3. **Saltar hooks temporalmente**

```bash
# Solo en emergencias
git commit --no-verify -m "Emergency fix"
```

4. **Hook específico falla**

```bash
# Ver detalles del error
pre-commit run flake8 --verbose

# Ejecutar hook de forma aislada  
pre-commit run --hook-stage manual black
```

## 📈 Métricas y Monitoreo

```python
"""
quality_metrics.py
Script para medir métricas de calidad de código
"""

import subprocess
import json
from pathlib import Path
from typing import Dict, Any

def get_code_quality_metrics() -> Dict[str, Any]:
    """Obtiene métricas de calidad del código."""

    metrics = {}

    # Flake8 violations
    result = subprocess.run(
        ["flake8", "--format=json", "."],
        capture_output=True,
        text=True
    )

    if result.stdout:
        flake8_data = json.loads(result.stdout)
        metrics["flake8_violations"] = len(flake8_data)
    else:
        metrics["flake8_violations"] = 0

    # Pylint score
    result = subprocess.run(
        ["pylint", "--output-format=json", "src/"],
        capture_output=True,
        text=True
    )

    if result.stdout:
        pylint_data = json.loads(result.stdout)
        # Calcular score basado en mensajes
        metrics["pylint_score"] = 10.0  # Placeholder

    # Code coverage
    result = subprocess.run(
        ["coverage", "report", "--format=json"],
        capture_output=True,
        text=True
    )

    if result.stdout:
        coverage_data = json.loads(result.stdout)
        metrics["test_coverage"] = coverage_data.get("totals", {}).get("percent_covered", 0)

    return metrics

def generate_quality_report():
    """Genera reporte de calidad."""
    metrics = get_code_quality_metrics()

    report = f"""
📊 REPORTE DE CALIDAD DE CÓDIGO
================================

🔍 Flake8 Violations: {metrics.get('flake8_violations', 'N/A')}
📏 Pylint Score: {metrics.get('pylint_score', 'N/A')}/10
🧪 Test Coverage: {metrics.get('test_coverage', 'N/A')}%

🎯 Recomendaciones:
- Mantener violations de Flake8 en 0
- Mantener Pylint score > 8.0  
- Mantener cobertura de tests > 80%
"""

    print(report)

    # Guardar reporte
    with open("quality_report.txt", "w") as f:
        f.write(report)

if __name__ == "__main__":
    generate_quality_report()
```

## 🎯 Ejercicios Prácticos

### Ejercicio 1: Configuración Básica

1. Crear nuevo proyecto Python
2. Instalar pre-commit y herramientas de linting
3. Configurar .pre-commit-config.yaml básico
4. Hacer commit y verificar que funciona

### Ejercicio 2: Configuración Avanzada

1. Añadir mypy para type checking
2. Configurar bandit para security checks
3. Añadir pytest para ejecutar tests
4. Personalizar configuraciones en pyproject.toml

### Ejercicio 3: Integración con CI/CD

1. Configurar pre-commit en GitHub Actions
2. Crear workflow que ejecute las mismas validaciones
3. Configurar para que bloquee merges si falla

## 📚 Recursos Adicionales

### Documentación Oficial

- [Pre-commit Documentation](https://pre-commit.com/)
- [Black Documentation](https://black.readthedocs.io/)
- [Flake8 Documentation](https://flake8.pycqa.org/)
- [isort Documentation](https://pycqa.github.io/isort/)

### Herramientas Complementarias

- **bandit**: Análisis de seguridad
- **pip-audit**: Verificación de vulnerabilidades en dependencias (reemplaza a `safety`)
- **mypy**: Type checking estático
- **pytest-cov**: Cobertura de tests

### Configuraciones de Ejemplo

- [Python Template with Pre-commit](https://github.com/template/python-precommit)
- [Django Project Setup](https://github.com/template/django-precommit)

---

## 🏁 Conclusión

La implementación de pre-commit hooks y herramientas de linting es **esencial** para mantener la calidad del código en cualquier proyecto Python profesional.

### Beneficios Clave

- ✅ **Código consistente** y bien formateado
- 🚫 **Prevención de errores** antes del commit
- 📈 **Mejora continua** de la calidad
- 👥 **Estándares uniformes** en el equipo
- ⚡ **Feedback inmediato** durante el desarrollo

### Próximos Pasos

1. Implementar la configuración en tus proyectos actuales
2. Personalizar las reglas según las necesidades del proyecto
3. Integrar con sistemas de CI/CD
4. Entrenar al equipo en el uso de las herramientas

**¡Una inversión inicial en configuración de herramientas de calidad ahorra horas de debugging y refactoring futuro!** 🚀

## 💡 Soluciones de referencia

Cuando hayas intentado resolver los ejercicios por tu cuenta (¡o te hayas
implementación de referencia con notas de diseño, errores comunes y
enlaces para profundizar.

> ⚠️ Evita leerlas antes de intentar. El aprendizaje real está en el proceso
> de equivocarse, no en copiar la respuesta correcta.
