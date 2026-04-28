# CI/CD Pipeline - Guía Completa

Esta guía explica el pipeline de CI/CD implementado para el curso de Python, incluyendo todas las herramientas de calidad de código y testing.

## 📋 Contenido

- [Resumen del Pipeline](#resumen-del-pipeline)
- [Configuración Local](#configuración-local)
- [Stages del Pipeline](#stages-del-pipeline)
- [Herramientas Utilizadas](#herramientas-utilizadas)
- [Comandos Útiles](#comandos-útiles)
- [Solución de Problemas](#solución-de-problemas)

## 🚀 Resumen del Pipeline

El pipeline consta de 8 stages que se ejecutan secuencialmente:

1. **Validate**: Validación de estructura y commits convencionales
2. **Lint**: Análisis de calidad de código (Python, JavaScript, Markdown)
3. **Test**: Ejecución de tests unitarios, BDD y de módulos
4. **Security**: Análisis de seguridad y vulnerabilidades
5. **Build**: Construcción de imagen Docker y paquete distribuible
6. **Integration**: Tests cross-módulo y end-to-end
7. **Documentation**: Validación de documentación y ortografía
8. **Deploy**: Validación final y preparación para despliegue

## ⚙️ Configuración Local

### Requisitos Previos

- **Python 3.12+** con `pip`
- **Node.js 16+** con `npm` (opcional, para herramientas de linting)
- **Git** configurado

### Instalación de Dependencias

```bash
# 1. Crear y activar entorno virtual
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 2. Instalar dependencias de Python
pip install -r requirements-master.txt

# 3. Instalar herramientas adicionales de Python
pip install black flake8 isort mypy pylint pytest behave bandit pip-audit

# 4. Instalar dependencias de Node.js (opcional)
npm install
```

### Ejecutar Pipeline Localmente

```bash
# Ejecutar todo el pipeline
python scripts/run_pipeline_local.py

# O ejecutar stages individuales (ver comandos abajo)
```

## 📁 Stages del Pipeline

### Stage 1: Validate

**Propósito**: Validar estructura del curso y commits convencionales

**Comandos**:

```bash
# Validar estructura
python scripts/validate_course.py --validate-only

# Validar commit convencional (último commit)
npx commitlint --from HEAD~1 --to HEAD
```

**Archivos de configuración**:

- `.commitlintrc.js` - Reglas para commits convencionales

### Stage 2: Lint

**Propósito**: Análisis de calidad de código en múltiples lenguajes

#### Python Linting

```bash
# Formato de código con black
black --check --diff .
black .  # Para aplicar cambios

# Orden de imports con isort
isort --check-only --diff .
isort .  # Para aplicar cambios

# Análisis de estilo con flake8
flake8 --config=.flake8 --show-source --statistics

# Verificación de tipos con mypy
mypy --config-file=mypy.ini .

# Análisis completo con pylint
pylint --rcfile=.pylintrc **/*.py
```

#### JavaScript Linting

```bash
# ESLint para archivos JavaScript
npx eslint **/*.js --ignore-pattern node_modules/
```

#### Markdown Linting

```bash
# Markdownlint para archivos Markdown
npx markdownlint-cli2 '**/*.md' --ignore-pattern node_modules/
```

**Archivos de configuración**:

- `.flake8` - Configuración de flake8
- `mypy.ini` - Configuración de mypy
- `.pylintrc` - Configuración de pylint
- `.eslintrc.js` - Configuración de ESLint
- `.markdownlint.json` - Configuración de markdownlint

### Stage 3: Test

**Propósito**: Ejecutar todos los tipos de tests

```bash
# Tests unitarios con pytest
python -m pytest --verbose --tb=short --cov=. --cov-report=xml

# Tests BDD con behave
behave --format=json -o behave-results.json

# Tests de módulos individuales
python -m pytest 01-python-basico/test_module.py -v
```

**Jobs específicos del pipeline** (`.gitlab-ci.yml`):

| Job              | Qué corre                                                  | Dependencia      |
| ---------------- | ---------------------------------------------------------- | ---------------- |
| `test:unit`      | pytest de cada proyecto en `proyectos-practicos/` (matrix) | —                |
| `test:bdd`       | behave sobre los `.feature` del curso                      | —                |
| `test:evaluador` | Meta-tests del paquete `evaluador/` (`pytest tests/`)      | —                |
| `test:modules`   | `python -m evaluador --json --strict` sobre los 9 módulos  | `test:evaluador` |

`test:modules` publica `progreso.json` como artifact (30 días) con el
score por módulo, competencias y detalle por check. Ver
[docs/RUBRICA.md](RUBRICA.md) para interpretación.

### Mirror a GitHub Actions

Además del pipeline completo de GitLab existe un workflow reducido
en [`.github/workflows/ci.yml`](../.github/workflows/ci.yml) que
corre los checks esenciales (lint, tests-infra, evaluador,
validate_course, lockfiles drift, renovate config) cuando el repo
se mira desde GitHub. Los jobs pesados (matrix multi-Python, scans
con templates de GitLab, build de Docker) se quedan en GitLab.

### Stage 4: Security

**Propósito**: Análisis de seguridad y vulnerabilidades

```bash
# Análisis de seguridad con bandit
bandit -r . -f json -o bandit-report.json

# Verificación de vulnerabilidades en dependencias con pip-audit
pip-audit --format=json --output=pip-audit-report.json
```

### Stage 5: Documentation

**Propósito**: Validar documentación y ortografía

```bash
# Verificación ortográfica
npx cspell '**/*.md' '**/*.py' --config cspell.json
```

**Archivos de configuración**:

- `cspell.json` - Diccionario y configuración ortográfica

### Stage 6: Deploy

**Propósito**: Validación final y preparación para despliegue

```bash
# Validación final completa
python scripts/validate_course.py
```

## 🛠️ Herramientas Utilizadas

### Python Tools

| Herramienta | Propósito | Configuración |
|-------------|-----------|---------------|
| **black** | Formato automático de código | `pyproject.toml` |
| **isort** | Ordenamiento de imports | `pyproject.toml` |
| **flake8** | Análisis de estilo PEP8 | `.flake8` |
| **mypy** | Verificación de tipos estáticos | `mypy.ini` |
| **pylint** | Análisis completo de código | `.pylintrc` |
| **pytest** | Framework de testing | `pyproject.toml` |
| **behave** | Testing BDD | Automático |
| **bandit** | Análisis de seguridad | Automático |
| **pip-audit** | Vulnerabilidades en dependencias | Automático |

### Node.js Tools

| Herramienta | Propósito | Configuración |
|-------------|-----------|---------------|
| **ESLint** | Linting JavaScript | `.eslintrc.js` |
| **markdownlint** | Linting Markdown | `.markdownlint.json` |
| **commitlint** | Validación commits | `.commitlintrc.js` |
| **cspell** | Corrección ortográfica | `cspell.json` |

## 💡 Comandos Útiles

### Desarrollo Diario

```bash
# Formatear código antes de commit
black .
isort .

# Verificar calidad completa
python scripts/run_pipeline_local.py

# Solo linting rápido
black --check . && isort --check . && flake8

# Ejecutar tests específicos
python -m pytest tests/ -v
behave features/
```

### Corrección de Problemas Comunes

```bash
# Arreglar formato automáticamente
black .
isort .

# Ver problemas de flake8 con contexto
flake8 --show-source --statistics

# Generar informe de pylint
pylint **/*.py --output-format=parseable > pylint-report.txt

# Ver cobertura de tests
python -m pytest --cov=. --cov-report=html
# Abrir htmlcov/index.html en el navegador
```

### Debugging CI/CD

```bash
# Verificar dependencias instaladas
python scripts/run_pipeline_local.py  # Incluye verificación de deps

# Ejecutar solo un stage específico
python -c "from run_pipeline_local import stage_lint; stage_lint()"

# Limpiar archivos temporales
rm -rf .pytest_cache/ .mypy_cache/ __pycache__/ .coverage htmlcov/
rm -f bandit-report.json pip-audit-report.json behave-results.json
```

## 🔧 Solución de Problemas

### Problemas Comunes

#### 1. Black formatting errors

```bash
# Problema: "would reformat X files"
# Solución: Aplicar formato automáticamente
black .
```

#### 2. Import order errors (isort)

```bash
# Problema: "Imports are incorrectly sorted"
# Solución: Reordenar imports automáticamente
isort .
```

#### 3. Flake8 line length

```bash
# Problema: "E501 line too long"
# Solución: Configurar en .flake8 o refactorizar
# max-line-length = 88 (compatible con black)
```

#### 4. MyPy type errors

```bash
# Problema: "error: Cannot determine type"
# Solución: Añadir type hints o ignore
# type: ignore  # Para líneas específicas
```

#### 5. Tests no encontrados

```bash
# Problema: "No tests ran"
# Solución: Verificar estructura de tests
# Tests deben estar en archivos test_*.py o *_test.py
# O en directorio tests/
```

#### 6. Dependencias Node.js faltantes

```bash
# Problema: "npx: command not found"
# Solución: Instalar Node.js y dependencias
npm install

# O usar alternativas Python
# markdownlint-cli2 → pymarkdown
# eslint → pylint para archivos .py
```

### Variables de Entorno Útiles

```bash
# Desactivar colores en salida
export NO_COLOR=1

# Nivel de verbosidad para pytest
export PYTEST_VERBOSITY=2
```

### Configuración de IDE

#### VS Code

Añadir a `.vscode/settings.json`:

```json
{
  "python.formatting.provider": "black",
  "python.linting.enabled": true,
  "python.linting.flake8Enabled": true,
  "python.linting.mypyEnabled": true,
  "python.testing.pytestEnabled": true,
  "eslint.enable": true,
  "markdownlint.config": {
    "extends": ".markdownlint.json"
  }
}
```

## 📊 Métricas de Calidad

El pipeline genera varios reportes:

- **coverage.xml** - Cobertura de tests
- **bandit-report.json** - Análisis de seguridad
- **pip-audit-report.json** - Vulnerabilidades de dependencias
- **behave-results.json** - Resultados de tests BDD
- **pylint-report.txt** - Análisis completo de código

## 🎯 Best Practices

1. **Ejecutar pipeline localmente** antes de hacer commit
2. **Commits convencionales**: `feat:`, `fix:`, `docs:`, etc.
3. **Tests primero**: Escribir tests antes que código
4. **Cobertura alta**: Objetivo mínimo 80%
5. **Documentación actualizada**: README y docstrings
6. **Seguridad**: Revisar reportes de bandit y pip-audit
7. **Código limpio**: Seguir PEP8 y configuraciones

## 📞 Soporte

Si tienes problemas:

1. Ejecuta `python scripts/run_pipeline_local.py` para diagnosis completa
2. Revisa los logs detallados de cada stage
3. Consulta la documentación de cada herramienta
4. Verifica las configuraciones en archivos `.flake8`, `mypy.ini`, etc.
