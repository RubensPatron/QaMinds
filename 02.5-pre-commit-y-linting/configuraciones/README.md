# Configuraciones de Herramientas de Calidad de Código

Este directorio contiene archivos de configuración profesionales para las principales herramientas de calidad de código Python. Estos archivos están listos para usar en proyectos reales y siguen las mejores prácticas de la industria.

## 📁 Archivos de Configuración

### `.pre-commit-config.yaml`

Configuración de **pre-commit hooks** que se ejecutan automáticamente antes de cada commit:

- **Black**: Formateador de código automático
- **isort**: Organizador de imports
- **Flake8**: Linter de estilo y errores
- **MyPy**: Verificador de tipos estáticos
- **Bandit**: Scanner de seguridad
- **Pylint**: Análisis estático avanzado

**Uso:**

```bash
# Instalar pre-commit
pip install pre-commit

# Copiar archivo a la raíz del proyecto
cp .pre-commit-config.yaml /ruta/proyecto/

# Instalar hooks
cd /ruta/proyecto
pre-commit install

# Ejecutar manualmente
pre-commit run --all-files
```

### `pyproject.toml`

Configuración moderna en formato TOML que incluye:

- **Metadatos del proyecto** (build-system, dependencies)
- **Configuración de Black** (formato de código)
- **Configuración de isort** (organización de imports)
- **Configuración de Bandit** (seguridad)
- **Configuración de Coverage** (cobertura de tests)

**Uso:**

```bash
# Copiar a la raíz del proyecto
cp pyproject.toml /ruta/proyecto/

# Las herramientas automáticamente detectan la configuración
black .
isort .
bandit -r .
```

### `.flake8`

Configuración detallada de **Flake8** con:

- Compatibilidad con Black (longitud de línea 88)
- Reglas de complejidad ciclomática
- Excepciones por tipo de archivo
- Configuración de plugins adicionales

**Uso:**

```bash
# Copiar al directorio del proyecto
cp .flake8 /ruta/proyecto/

# Ejecutar Flake8
flake8 .
```

### `mypy.ini`

Configuración estricta de **MyPy** que incluye:

- Análisis de tipos estático estricto
- Configuraciones específicas por módulo
- Soporte para librerías externas comunes
- Configuración para tests y archivos especiales

**Uso:**

```bash
# Copiar al directorio del proyecto
cp mypy.ini /ruta/proyecto/

# Ejecutar MyPy
mypy .
```

### `pylintrc`

Configuración completa de **Pylint** con:

- Convenciones de nombres snake_case/PascalCase
- Límites de complejidad moderados
- Plugins adicionales habilitados
- Configuración para diferentes tipos de archivos

**Uso:**

```bash
# Copiar al directorio del proyecto
cp pylintrc /ruta/proyecto/

# Ejecutar Pylint
pylint mi_modulo.py
```

## 🚀 Configuración Rápida de Proyecto

Para configurar un nuevo proyecto con todas estas herramientas:

```bash
# 1. Crear estructura del proyecto
mkdir mi_proyecto && cd mi_proyecto
python -m venv .venv
source .venv/bin/activate  # En Windows: .venv\\Scripts\\activate

# 2. Copiar archivos de configuración
cp /ruta/configuraciones/* .

# 3. Instalar dependencias
pip install black isort flake8 mypy pylint bandit pre-commit

# 4. Configurar pre-commit
pre-commit install

# 5. ¡Listo! Ahora todos los commits pasarán por verificación automática
```

## 🔧 Personalización

Estos archivos están diseñados para ser un punto de partida sólido. Puedes personalizarlos según las necesidades específicas de tu proyecto:

- **Cambiar longitud de línea**: Modifica `max-line-length` en `.flake8` y `line-length` en `pyproject.toml`
- **Ajustar reglas de MyPy**: Modifica la sección `[mypy]` en `mypy.ini`
- **Personalizar Pylint**: Ajusta límites en la sección `[REFACTORING]` de `pylintrc`
- **Modificar hooks de pre-commit**: Edita `.pre-commit-config.yaml`

## 📚 Recursos Adicionales

- [Black Documentation](https://black.readthedocs.io/)
- [isort Documentation](https://pycqa.github.io/isort/)
- [Flake8 Documentation](https://flake8.pycqa.org/)
- [MyPy Documentation](https://mypy.readthedocs.io/)
- [Pylint Documentation](https://pylint.pycqa.org/)
- [Bandit Documentation](https://bandit.readthedocs.io/)
- [Pre-commit Documentation](https://pre-commit.com/)

## ✅ Compatibilidad

Todas las configuraciones están diseñadas para ser compatibles entre sí:

- **Black + Flake8**: Sin conflictos de formato
- **Black + isort**: Importes organizados correctamente
- **MyPy + Pylint**: Sin duplicación de verificaciones
- **Pre-commit**: Ejecuta herramientas en el orden correcto

¡Estas configuraciones te ayudarán a mantener un código Python profesional y de alta calidad! 🐍✨
extend-ignore = ["E203", "W503"]

```text

### `setup.cfg` - Configuración Alternativa
```ini
[flake8]
max-line-length = 88
exclude = .git,__pycache__,build,dist
ignore = E203,W503

[pylint]
disable = line-too-long
```

## 🚀 Uso de las Configuraciones

1. Copia los archivos de configuración a tu proyecto
2. Instala las herramientas: `pip install pre-commit black flake8 isort`
3. Instala los hooks: `pre-commit install`
4. ¡Listo para usar!
