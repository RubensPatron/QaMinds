# 📦 Módulo 3: Pip y Gestión de Paquetes ✅ COMPLETADO

> **Estado**: ✅ **MÓDULO COMPLETADO** - Ejercicios de instalación y gestión implementados.
> **Progreso del Curso**: 3/8 módulos principales | 🎯 Dominando el ecosistema Python

## 📖 Objetivos

- ✅ Dominar pip para instalación y gestión de paquetes Python
- ✅ Entender el ecosistema PyPI (Python Package Index)
- ✅ Gestionar versiones y dependencias eficientemente
- ✅ Crear y distribuir paquetes Python propios
- ✅ Manejar conflictos de dependencias

## 🎯 ¿Qué es pip

**pip** (Pip Installs Packages) es el gestor de paquetes estándar para Python que permite:

- 📦 **Instalar** paquetes desde PyPI
- 🔄 **Actualizar** paquetes existentes
- 🗑️ **Desinstalar** paquetes
- 📋 **Gestionar** listas de dependencias
- 🔍 **Buscar** paquetes disponibles

## 📋 Comandos Básicos de pip

✅ **Si ejecutaste `python scripts/setup_inicial.py`, tu ambiente virtual está listo!**

**Para verificar tu configuración:**

```bash
# Verificar ambiente virtual activo
python -c "import sys; print('✅ Ambiente virtual activo' if sys.prefix != sys.base_prefix else '❌ Activar ambiente virtual')"

# Si no está activo:
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### Instalación de Paquetes

```bash
# Instalar paquete más reciente (en ambiente virtual activo)
pip install requests

# Instalar versión específica
pip install requests==2.28.0

# Instalar versión mínima
pip install requests>=2.25.0

# Instalar versión con rango
pip install "requests>=2.25.0,<3.0.0"

# Instalar desde requirements.txt
pip install -r requirements.txt

# Instalar en modo editable (desarrollo)
pip install -e .

# Instalar desde URL
pip install git+https://github.com/usuario/repositorio.git

# Instalar desde archivo local
pip install ./mi-paquete/
```

### Gestión de Paquetes

```bash
# Listar paquetes instalados
pip list

# Listar con formato específico
pip list --format=freeze
pip list --format=json

# Mostrar información de un paquete
pip show requests

# Verificar dependencias
pip check

# Buscar paquetes (deprecated, usar web)
pip search nombre  # Ya no funciona
```

### Actualización y Desinstalación

```bash
# Actualizar paquete
pip install --upgrade requests
pip install -U requests  # Forma corta

# Actualizar pip mismo
pip install --upgrade pip
python -m pip install --upgrade pip  # Más seguro

# Desinstalar paquete
pip uninstall requests

# Desinstalar con confirmación automática
pip uninstall requests -y

# Desinstalar múltiples paquetes
pip uninstall requests flask django -y
```

## 📄 requirements.txt

### Crear requirements.txt

```bash
# Generar desde ambiente actual
pip freeze > requirements.txt

# Ver contenido típico
cat requirements.txt
# requests==2.28.0
# flask==2.3.2
# pytest==7.4.0
```

### Formatos de requirements.txt

```txt
# requirements.txt - Diferentes formatos de especificación

# ===== VERSIÓN EXACTA =====
requests==2.28.0
flask==2.3.2

# ===== VERSIÓN MÍNIMA =====
numpy>=1.20.0
pandas>=1.5.0

# ===== RANGO DE VERSIONES =====
django>=4.0.0,<5.0.0
pytest>=7.0.0,<8.0.0

# ===== VERSIÓN COMPATIBLE =====
matplotlib~=3.5.0  # Acepta 3.5.x pero no 3.6.x

# ===== DESDE GIT =====
git+https://github.com/usuario/repo.git@v1.0#egg=mipaquete

# ===== DESDE URL =====
https://files.pythonhosted.org/packages/.../requests-2.28.0.tar.gz

# ===== PAQUETES OPCIONALES =====
# Solo para desarrollo
pytest>=7.0.0  # dev
black>=22.0.0  # dev
flake8>=5.0.0  # dev

# Solo para producción  
gunicorn>=20.1.0  # prod
psycopg2>=2.9.0  # prod

# ===== CON COMENTARIOS =====
# Web framework
flask==2.3.2
requests==2.28.0  # HTTP client

# Testing
pytest==7.4.0
pytest-cov==4.1.0  # Coverage reports

# ===== REFERENCIAS A OTROS ARCHIVOS =====
-r requirements-base.txt
-r requirements-dev.txt
```

### Múltiples Archivos de Requirements

```bash
# Estructura recomendada
requirements/
├── base.txt          # Dependencias básicas
├── development.txt   # Para desarrollo
├── production.txt    # Para producción
├── testing.txt       # Para testing
└── local.txt        # Configuración local
```

```txt
# requirements/base.txt
flask>=2.3.0
requests>=2.28.0
sqlalchemy>=1.4.0

# requirements/development.txt
-r base.txt
pytest>=7.4.0
black>=22.0.0
flake8>=5.0.0
jupyter>=1.0.0

# requirements/production.txt
-r base.txt
gunicorn>=20.1.0
psycopg2-binary>=2.9.0

# requirements/testing.txt
-r base.txt
pytest>=7.4.0
pytest-cov>=4.1.0
pytest-mock>=3.8.0
```

## 🔍 PyPI - Python Package Index

### Buscar Paquetes

- **Web**: https://pypi.org/
- **Buscar por categoría**: https://pypi.org/search/
- **Trending**: GitHub trending, awesome-python lists

### Información de Paquetes

```bash
# Ver información detallada
pip show requests

# Información con dependencias
pip show --verbose requests

# Ver archivos instalados
pip show --files requests
```

### Evaluar Calidad de Paquetes

```python
# Criterios para evaluar un paquete PyPI:
# ✅ Mantenimiento activo (últimos commits)
# ✅ Buena documentación
# ✅ Tests automatizados
# ✅ Licencia clara
# ✅ Descarga frecuentes
# ✅ Issues resueltos rápidamente
# ✅ Compatibilidad con Python actual
```

## 🛠️ Herramientas Avanzadas

### pip-tools

```bash
# Instalar pip-tools
pip install pip-tools

# Crear requirements.in (requirements más flexibles)
echo "django>=4.0" > requirements.in
echo "requests" >> requirements.in

# Compilar a requirements.txt con versiones exactas
pip-compile requirements.in

# Sincronizar ambiente con requirements.txt
pip-sync requirements.txt

# Actualizar paquetes
pip-compile --upgrade requirements.in
```

### pipx (Para herramientas CLI)

```bash
# Instalar pipx
pip install pipx

# Instalar herramientas CLI en ambientes aislados
pipx install black
pipx install flake8
pipx install youtube-dl

# Listar herramientas instaladas
pipx list

# Ejecutar herramienta sin instalar
pipx run black --version
```

### Poetry (Gestión Moderna)

```bash
# Instalar Poetry
curl -sSL https://install.python-poetry.org | python3 -

# Inicializar proyecto
poetry init

# Instalar dependencias
poetry add requests
poetry add pytest --group dev

# Instalar desde pyproject.toml
poetry install

# Actualizar dependencias
poetry update

# Ver dependencias
poetry show --tree
```

## 📦 Crear tu Propio Paquete

### Estructura Básica

```text
mi-paquete/
├── src/
│   └── mi_paquete/
│       ├── __init__.py
│       └── main.py
├── tests/
│   └── test_main.py
├── README.md
├── LICENSE
├── pyproject.toml
└── setup.py (legacy)
```

### pyproject.toml (Moderno)

```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "mi-paquete"
version = "0.1.0"
description = "Mi paquete Python increíble"
readme = "README.md"
authors = [
    {name = "Tu Nombre", email = "tu@email.com"}
]
license = {text = "MIT"}
requires-python = ">=3.12"
dependencies = [
    "requests>=2.28.0",
    "click>=8.1.0"
]

[project.optional-dependencies]
dev = [
    "pytest>=7.4.0",
    "black>=22.0.0",
    "flake8>=5.0.0"
]
test = [
    "pytest>=7.4.0",
    "pytest-cov>=4.1.0"
]

[project.urls]
Homepage = "https://github.com/usuario/mi-paquete"
Repository = "https://github.com/usuario/mi-paquete.git"
Documentation = "https://mi-paquete.readthedocs.io"

[project.scripts]
mi-comando = "mi_paquete.main:main"

[tool.black]
line-length = 88

[tool.pytest.ini_options]
testpaths = ["tests"]
```

### Construir y Distribuir

```bash
# Construir el paquete
python -m build

# Subir a PyPI de prueba
python -m twine upload --repository testpypi dist/*

# Subir a PyPI oficial
python -m twine upload dist/*

# Instalar desde PyPI local
pip install mi-paquete
```

## 🔧 Configuración Avanzada

### pip.conf / pip.ini

```ini
# Linux/Mac: ~/.pip/pip.conf
# Windows: %APPDATA%\pip\pip.ini

[global]
timeout = 60
index-url = https://pypi.org/simple/
trusted-host = pypi.org
               files.pythonhosted.org

[install]
upgrade-strategy = only-if-needed
```

### Variables de Entorno

```bash
# Configurar índice personalizado
export PIP_INDEX_URL=https://my-pypi.company.com/simple/
export PIP_TRUSTED_HOST=my-pypi.company.com

# Cache de pip
export PIP_CACHE_DIR=/path/to/cache

# No usar cache
export PIP_NO_CACHE_DIR=1
```

## 🚨 Resolución de Problemas

### Conflictos de Dependencias

```bash
# Ver árbol de dependencias
pip show --verbose package-name

# Usar pipdeptree para visualizar
pip install pipdeptree
pipdeptree

# Encontrar conflictos
pipdeptree --warn conflict

# Resolver con pip-tools
pip-compile --resolver=backtracking requirements.in
```

### Problemas Comunes

```bash
# Error de permisos (evitar sudo)
pip install --user package-name

# Problemas de SSL
pip install --trusted-host pypi.org package-name

# Instalar desde source si no hay wheel
pip install --no-binary :all: package-name

# Forzar reinstalación
pip install --force-reinstall package-name

# Limpiar cache de pip
pip cache purge
```

## 🎯 Ejercicios Prácticos

### Ejercicio 1: Gestión Básica de Paquetes

1. Crear ambiente virtual
2. Instalar requests, flask, pytest
3. Generar requirements.txt
4. Recrear ambiente desde requirements.txt

### Ejercicio 2: Múltiples Environments

1. Crear requirements para dev/prod/test
2. Comparar diferencias entre ambientes
3. Automatizar setup de cada ambiente

### Ejercicio 3: Crear Paquete Propio

1. Crear estructura de paquete
2. Implementar funcionalidad básica
3. Agregar tests y documentación
4. Construir y distribuir localmente

## 🔗 Integración con Módulos Anteriores

### Conexión con Ambientes Virtuales (Módulo 2)

```bash
# Flujo completo: ambiente + paquetes
# 1. Crear ambiente virtual
python -m venv mi_proyecto_env

# 2. Activar ambiente (Windows)
mi_proyecto_env\Scripts\activate
# O Linux/Mac:
source mi_proyecto_env/bin/activate

# 3. Actualizar pip
pip install --upgrade pip

# 4. Instalar dependencias del proyecto
pip install -r requirements.txt

# 5. Instalar proyecto en modo desarrollo
pip install -e .
```

### Integración con Pre-commit (Módulo 2.5)

```yaml
# .pre-commit-config.yaml - Validar requirements
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.4.0
    hooks:
      - id: requirements-txt-fixer  # Ordenar requirements.txt
      - id: check-requirements-txt  # Validar formato

  - repo: https://github.com/jazzband/pip-tools
    rev: 6.14.0
    hooks:
      - id: pip-compile
        files: ^requirements/.*\.in$
        args: [--resolver=backtracking]
```

### Workflow Integrado

```bash
# Setup completo de proyecto nuevo
# 1. Crear directorio y ambiente
mkdir mi_proyecto && cd mi_proyecto
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# 2. Configurar pip y herramientas básicas
pip install --upgrade pip setuptools wheel
pip install pip-tools pre-commit

# 3. Crear estructura de requirements
mkdir requirements
echo "flask>=2.3.0" > requirements/base.in
echo "-r base.in" > requirements/dev.in
echo "pytest>=7.4.0" >> requirements/dev.in
echo "black>=22.0.0" >> requirements/dev.in

# 4. Compilar requirements
pip-compile requirements/base.in
pip-compile requirements/dev.in

# 5. Instalar dependencias
pip install -r requirements/dev.txt

# 6. Configurar pre-commit
pre-commit install
```

## ⚠️ Buenas Prácticas

### ✅ DO

- **Especifica versiones** en requirements.txt
- **Usa ambientes virtuales** siempre
- **Pin dependencies** para producción
- **Separa** requirements dev/prod
- **Actualiza** dependencias regularmente

### ❌ DON'T

- No instales **sistemáticamente** paquetes globales
- No uses **sudo pip install**
- No ignores **warnings** de seguridad
- No uses **paquetes abandonados**
- No hardcodees **versiones muy estrictas** en librerías

## � Casos de Uso Avanzados

### Desarrollo de Aplicaciones Empresariales

```bash
# Estructura para proyecto empresarial
proyecto/
├── requirements/
│   ├── base.in              # Dependencias core
│   ├── local.in             # Desarrollo local
│   ├── production.in        # Servidor producción
│   ├── testing.in           # CI/CD y testing
│   └── staging.in           # Servidor staging
├── src/
│   └── mi_app/
├── tests/
├── docs/
├── docker/
├── .pre-commit-config.yaml
├── pyproject.toml
└── Makefile
```

### Makefile para Automatización

```makefile
# Makefile para gestión automatizada
.PHONY: install dev-install update-deps clean test lint

# Instalación básica
install:
 pip install -r requirements/production.txt

# Instalación para desarrollo
dev-install:
 pip install -r requirements/local.txt
 pre-commit install

# Actualizar dependencias
update-deps:
 pip-compile --upgrade requirements/base.in
 pip-compile --upgrade requirements/local.in
 pip-compile --upgrade requirements/production.in

# Sincronizar ambiente actual
sync:
 pip-sync requirements/local.txt

# Verificar dependencias
check-deps:
 pip check
 pipdeptree --warn conflict

# Limpiar archivos temporales
clean:
 find . -type f -name "*.pyc" -delete
 find . -type d -name "__pycache__" -delete
 find . -type d -name "*.egg-info" -exec rm -rf {} +

# Testing con diferentes entornos
test:
 pytest tests/ -v --cov=src/

# Linting y formato
lint:
 black --check src/ tests/
 flake8 src/ tests/
 mypy src/

format:
 black src/ tests/
 isort src/ tests/
```

### Docker + Requirements

```dockerfile
# Dockerfile optimizado con pip
FROM python:3.12-slim

WORKDIR /app

# Instalar dependencias del sistema
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Actualizar pip
RUN pip install --upgrade pip

# Copiar requirements primero (cache Docker)
COPY requirements/production.txt requirements.txt

# Instalar dependencias Python
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código de aplicación
COPY src/ /app/src/

# Instalar aplicación
RUN pip install -e .

# Usuario no-root por seguridad
RUN useradd --create-home --shell /bin/bash app
USER app

CMD ["python", "-m", "mi_app"]
```

### GitHub Actions + pip

```yaml
# .github/workflows/ci.yml
name: CI

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: [3.12, 3.13, 3.14]

    steps:
    - uses: actions/checkout@v3

    - name: Set up Python ${{ matrix.python-version }}
      uses: actions/setup-python@v4
      with:
        python-version: ${{ matrix.python-version }}

    - name: Cache pip dependencies
      uses: actions/cache@v3
      with:
        path: ~/.cache/pip
        key: ${{ runner.os }}-pip-${{ hashFiles('requirements/testing.txt') }}

    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements/testing.txt

    - name: Run tests
      run: |
        pytest tests/ --cov=src/ --cov-report=xml

    - name: Upload coverage to Codecov
      uses: codecov/codecov-action@v3
```

## �📚 Herramientas del Ecosistema

- **pip-tools**: Gestión precisa de dependencias
- **Poetry**: Gestión moderna de proyectos
- **Pipenv**: Combina pip y virtualenv
- **conda**: Especialmente para ciencia de datos
- **pipx**: Para herramientas CLI
- **twine**: Para subir paquetes a PyPI

## 🧪 Ejercicios Prácticos del Módulo

### 🚀 Ejecutar Ejercicios Interactivos

```bash
# Ejecutar el sistema completo de ejercicios
python ejercicio_pip_practica.py

# Verificar instalación y funcionalidad del módulo
python verificar_modulo.py
```

### 📋 Ejercicios Disponibles

1. **Análisis de ambiente actual** - Inspeccionar paquetes y configuración
2. **Requirements múltiples** - Crear estructura de archivos por entorno  
3. **Conflictos de dependencias** - Simular y resolver problemas comunes
4. **Mini-paquete Python** - Crear tu propio paquete con pyproject.toml
5. **Comparar ambientes** - Analizar diferencias entre configuraciones
6. **Herramientas avanzadas** - Usar pip-tools y flujos modernos

### 🎯 Objetivos de Aprendizaje

Al completar los ejercicios tendrás experiencia práctica en:

- ✅ Gestión profesional de dependencias
- ✅ Creación y distribución de paquetes
- ✅ Resolución de conflictos complejos
- ✅ Integración con herramientas de desarrollo
- ✅ Automatización de workflows con pip

## ⏱️ Tiempo Estimado: 3-5 días

**Próximo módulo**: [04-behave-bdd](../04-behave-bdd/README.md) - Testing con Behavior Driven Development

---

**📖 Tutorial completo** | **🛠️ Ejercicios prácticos** | **🔧 Verificación automática**

## 💡 Soluciones de referencia

Cuando hayas intentado resolver los ejercicios por tu cuenta (¡o te hayas
implementación de referencia con notas de diseño, errores comunes y
enlaces para profundizar.

> ⚠️ Evita leerlas antes de intentar. El aprendizaje real está en el proceso
> de equivocarse, no en copiar la respuesta correcta.
