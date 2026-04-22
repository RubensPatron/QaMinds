# 🐍 Proyecto Completo de Aprendizaje Python

Un proyecto estructurado para aprender Python desde cero hasta testing móvil con herramientas profesionales, incluyendo calidad de código y testing avanzado.

## 📋 Ruta de Aprendizaje

### Nivel Básico - Fundamentos
- **01-python-basico**: Fundamentos completos del lenguaje Python (✅ COMPLETO)
- **02-ambientes-virtuales**: Gestión de entornos virtuales (venv, virtualenv, conda)
- **02.5-pre-commit-y-linting**: Pre-commit hooks, linters y herramientas de calidad (🆕 NUEVO)
- **03-pip-y-paquetes**: Instalación y gestión de paquetes Python

### Nivel Intermedio - Testing y Control de Versiones
- **04-behave-bdd**: Testing con Behavior Driven Development + Data Driven Testing (🔄 EXPANDIDO)
- **05-git-basico**: Control de versiones con Git
- **06-gitlab-cicd**: CI/CD con GitLab + integración de calidad y testing (🔄 MEJORADO)

### Nivel Avanzado - Mobile Testing
- **07-appium-mobile-testing**: Automatización de testing en móviles
- **08-android-studio**: Configuración para desarrollo Android (📁 CONSOLIDADO)

### Proyectos Prácticos
- **proyectos-practicos**: Aplicaciones completas integrando todo lo aprendido

## 🎯 Objetivos del Proyecto

Al completar este curso sabrás:
- ✅ Programar en Python con buenas prácticas y estilo profesional
- ✅ Configurar pre-commit hooks y herramientas de linting automático
- ✅ Gestionar ambientes virtuales y dependencias
- ✅ Implementar testing automatizado con BDD y data driven testing
- ✅ Usar Git y GitLab para control de versiones con pipelines de calidad
- ✅ Automatizar testing de aplicaciones móviles Android
- ✅ Configurar un entorno de desarrollo móvil completo
- ✅ Integrar calidad de código en pipelines de CI/CD

## 🚀 Cómo Empezar

1. **Instala Python**: Asegúrate de tener Python 3.9+ instalado
2. **Comienza por el módulo 01**: Cada carpeta tiene su propio README con instrucciones detalladas
3. **Sigue el orden**: Los módulos están diseñados para ser completados secuencialmente
4. **Configura calidad desde el inicio**: El módulo 2.5 te enseña a configurar herramientas profesionales
5. **Practica constantemente**: Cada módulo incluye ejercicios prácticos y proyectos

## 🆕 Novedades en Esta Versión

### ✨ Nuevo Módulo: Pre-commit y Linting (2.5)
- Configuración completa de pre-commit hooks
- Integración de Black, Flake8, isort, MyPy
- Automatización de calidad de código
- Configuraciones para diferentes tipos de proyecto
- Ejercicios prácticos interactivos

### 🔄 Behave Expandido con Data Driven Testing
- Scenario Outline con múltiples Examples
- Carga de datos desde CSV y JSON
- Data providers dinámicos con Faker
- Integración con bases de datos
- Testing con datos sensibles encriptados
- Reportes avanzados de cobertura de datos

### 🚀 GitLab CI/CD Mejorado
- Integración completa con pre-commit hooks
- Pipelines de calidad automatizados
- Testing data driven en CI/CD
- Múltiples ambientes (dev, staging, prod)
- Métricas de código y reportes automáticos

### 📁 Estructura Optimizada
- Eliminados módulos duplicados
- Organización mejorada de contenidos
- Documentación más detallada
- Ejercicios completamente funcionales

## 📚 Recursos Adicionales

- [Documentación oficial de Python](https://docs.python.org/)
- [Pre-commit Documentation](https://pre-commit.com/)
- [Black Code Formatter](https://black.readthedocs.io/)
- [Guía de Behave](https://behave.readthedocs.io/)
- [Documentación de Appium](http://appium.io/docs/)
- [GitLab CI/CD Documentation](https://docs.gitlab.com/ee/ci/)
- [Git Documentation](https://git-scm.com/doc)

## ⏰ Tiempo Estimado

- **Principiante**: 10-14 semanas (incluye nuevo módulo de calidad)
- **Con experiencia en programación**: 6-8 semanas
- **Solo módulos específicos**: 1-2 semanas por módulo

## 🛠️ Herramientas que Aprenderás

### 🐍 Python y Ecosistema
- Python 3.9+ con buenas prácticas
- Gestión de ambientes virtuales
- Instalación y manejo de paquetes

### 🔧 Calidad de Código
- **Pre-commit hooks** para validación automática
- **Black** para formateo consistente
- **Flake8** para análisis de estilo
- **isort** para organización de imports
- **MyPy** para type checking
- **Bandit** para análisis de seguridad

### 🧪 Testing Avanzado
- **Behave** para BDD (Behavior Driven Development)
- **Data Driven Testing** con múltiples fuentes de datos
- **Scenario Outline** con Examples
- **Faker** para generación de datos de prueba
- **Pytest** para testing unitario

### 🔄 DevOps y CI/CD
- **Git** para control de versiones
- **GitLab CI/CD** para pipelines automatizados
- **Docker** para contenedores
- Despliegue automático con calidad

### 📱 Mobile Testing
- **Appium** para automatización móvil
- **Android Studio** para desarrollo
- **Selenium** para web testing

## 🔧 Troubleshooting Común

### 🐍 Problemas con Python

**Error: "pip no reconocido como comando"**
- **Windows**: Reinstalar Python marcando "Add to PATH"
- **Linux/Mac**: `sudo apt install python3-pip` o `brew install python`
- **Verificar**: `python --version` y `pip --version`

**Error: "Permiso denegado al instalar paquetes"**
- **Nunca uses sudo con pip** - usar ambiente virtual
- Crear venv: `python -m venv mi_proyecto`
- Activar venv y luego instalar: `pip install paquete`

**Error: "ModuleNotFoundError" después de instalar**
- Verificar que estés en el ambiente virtual correcto
- Verificar intérprete en tu IDE (VS Code/PyCharm)
- Reinstalar en el ambiente correcto

### 🔧 Problemas con Pre-commit

**Pre-commit hooks fallan constantemente**
```bash
# Actualizar hooks
pre-commit autoupdate

# Ejecutar en todos los archivos
pre-commit run --all-files

# Saltar hooks temporalmente (NO recomendado)
git commit --no-verify -m "mensaje"
```

**Black y Flake8 en conflicto**
- Usar configuración en `pyproject.toml`:
```toml
[tool.flake8]
max-line-length = 88
extend-ignore = ["E203", "W503"]
```

### 🧪 Problemas con Testing

**Behave no encuentra archivos .feature**
- Verificar estructura: `features/` con `steps/` y archivos `.feature`
- Ejecutar desde directorio raíz del proyecto
- Verificar que `environment.py` esté configurado

**Tests pasan localmente pero fallan en CI/CD**
- Verificar dependencias en `requirements.txt`
- Problemas de paths absolutos vs relativos
- Variables de entorno faltantes
- Diferencias de sistema operativo

### 📱 Problemas con Mobile Testing

**Appium no se conecta al emulador Android**
- Verificar que ADB esté en PATH: `adb devices`
- Verificar emulador encendido: Android Studio > AVD Manager
- Verificar puertos: Appium en 4723, emulador en 5554

**Error: "Selenium WebDriver not found"**
```bash
# Instalar webdriver-manager
pip install webdriver-manager

# En código Python:
from webdriver_manager.chrome import ChromeDriverManager
driver = webdriver.Chrome(ChromeDriverManager().install())
```

### 🌐 Problemas con Git/GitLab

**Error: "Permission denied (publickey)"**
```bash
# Generar nueva clave SSH
ssh-keygen -t ed25519 -C "tu-email@ejemplo.com"

# Agregar a SSH agent
ssh-add ~/.ssh/id_ed25519

# Copiar clave pública a GitLab/GitHub
cat ~/.ssh/id_ed25519.pub
```

**Pipeline de GitLab CI/CD falla**
- Verificar sintaxis de `.gitlab-ci.yml` en GitLab > CI/CD > Lint
- Revisar logs detallados en GitLab > CI/CD > Pipelines
- Verificar variables de entorno en Settings > CI/CD > Variables

### 🖥️ Problemas con IDEs

**VS Code no reconoce intérprete de Python**
- `Ctrl+Shift+P` → "Python: Select Interpreter"
- Seleccionar el intérprete del ambiente virtual
- Reiniciar VS Code si es necesario

**PyCharm problemas con ambiente virtual**
- File > Settings > Project > Python Interpreter
- Add Interpreter > Existing Environment
- Seleccionar `venv/Scripts/python.exe` (Windows) o `venv/bin/python` (Linux/Mac)

### 🆘 Obtener Ayuda

**Recursos recomendados:**
- 📚 [Documentación oficial Python](https://docs.python.org/)
- 💬 [Stack Overflow Python](https://stackoverflow.com/questions/tagged/python)
- 🐛 [Documentación del proyecto](docs/) o Issues en tu repositorio
- 💡 [Reddit Python](https://reddit.com/r/Python)
- 📖 [Real Python](https://realpython.com/)

**Al reportar problemas, incluye:**
- Versión de Python: `python --version`
- Sistema operativo y versión
- Comando exacto que ejecutaste
- Mensaje de error completo
- Contexto: ¿qué intentabas hacer?

---

**¡Buena suerte en tu viaje de aprendizaje!** 🎉