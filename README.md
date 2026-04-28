# 🐍 Proyecto Completo de Aprendizaje Python

Un proyecto estructurado para aprender Python desde cero hasta testing móvil con herramientas profesionales, incluyendo calidad de código y testing avanzado.

## 📋 Ruta de Aprendizaje

### Nivel Básico - Fundamentos

- **01-python-basico**: Fundamentos completos del lenguaje Python (✅ COMPLETADO)
- **02-ambientes-virtuales**: Gestión de entornos virtuales (venv, virtualenv, conda) (✅ COMPLETADO)
- **02.5-pre-commit-y-linting**: Pre-commit hooks, linters y herramientas de calidad (✅ COMPLETADO)
- **03-pip-y-paquetes**: Instalación y gestión de paquetes Python (✅ COMPLETADO)

### Nivel Intermedio - Testing y Control de Versiones

- **04-behave-bdd**: Testing con Behavior Driven Development + Data Driven Testing (✅ COMPLETADO)
- **05-git-basico**: Control de versiones con Git (✅ COMPLETADO)
- **06-gitlab-cicd**: CI/CD con GitLab + integración de calidad y testing (✅ COMPLETADO)

### Nivel Avanzado - Mobile Testing

- **07-appium-mobile-testing**: Automatización de testing en móviles (✅ COMPLETADO)
- **08-android-studio**: Configuración para desarrollo Android (✅ COMPLETADO)

### Proyectos Prácticos

- **proyectos-practicos**: Aplicaciones completas integrando todo lo aprendido
    - **01-calculadora-web**: Calculadora web completa con Flask, BDD, CI/CD (✅ COMPLETADO)
    - **02-task-manager**: App con backend API REST, tests pytest/Behave y testing móvil con Appium (FakeDriver) (✅ COMPLETADO — alcance del curso; APK Android nativo opcional, ver módulo 08)
    - **03-ecommerce-api**: API completa de e-commerce con FastAPI (📋 PLANIFICADO)
    - **04-game-testing-suite**: Suite experta de testing para videojuegos (📋 PLANIFICADO)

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

👉 **¿Primera vez?** Sigue la guía rápida: [**docs/QUICKSTART.md**](docs/QUICKSTART.md)
(clonar → venv → primer check verde en ≈15 minutos).

📏 **¿Cómo se califica?** Consulta [**docs/RUBRICA.md**](docs/RUBRICA.md) para
ver pesos por módulo, categorías de checks y competencias.

✅ **CONFIGURACIÓN AUTOMÁTICA DE AMBIENTE VIRTUAL**
El curso crea y configura automáticamente el ambiente virtual.
¡No necesitas hacer nada manualmente!

### 📋 Pasos de Configuración

1. **Instala Python**: Asegúrate de tener Python 3.12+ instalado
2. **🛠️ Setup Automatizado (Recomendado)**:

   ```bash
   # El script crea el ambiente virtual Y lo configura automáticamente
   python scripts/setup_inicial.py

   # Si necesitas activar el ambiente después:
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```

3. **🔍 Setup Manual (Solo si es necesario)**:

   ```bash
   # Crear ambiente virtual
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate

   # Instalar dependencias
   pip install -r requirements-master.txt
   ```

4. **Comienza por el módulo 01**: Cada carpeta tiene instrucciones detalladas
5. **Sigue el orden**: Los módulos están diseñados secuencialmente
6. **Configura calidad**: El módulo 2.5 enseña herramientas profesionales
7. **Practica constantemente**: Cada módulo incluye ejercicios prácticos

### 🧪 Evaluar tu progreso

El paquete [`evaluador/`](evaluador/) corre los `checks.py` de cada
módulo y reporta score + competencias. No requiere dependencias
externas (solo stdlib):

```bash
python -m evaluador                      # evalúa todos los módulos
python -m evaluador 01-python-basico     # un módulo específico
python -m evaluador --json               # genera progreso.json
python -m evaluador --strict             # sale !=0 si falla (útil en CI)
```

Los pesos y criterios se documentan en [**docs/RUBRICA.md**](docs/RUBRICA.md).
Las soluciones de referencia viven en `<módulo>/soluciones/`.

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

### 📖 **Documentación Completa**

- 📋 **[Guía de Navegación](docs/NAVEGACION.md)** - Acceso rápido a todos los módulos y proyectos
- 📊 **[Estado del Curso](docs/ESTADO_CURSO.md)** - Progreso detallado y logros desbloqueados  
- 📚 **[Índice de Documentación](docs/INDICE_DOCUMENTACION.md)** - Catálogo completo de toda la documentación
- ⚙️ **[Setup Inicial Automatizado](scripts/setup_inicial.py)** - Configuración completa del entorno
- 📦 **[Requirements Master](requirements-master.txt)** - 150+ dependencias organizadas

### 🌐 **Referencias Técnicas**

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
- **Proyectos prácticos**: 2-4 semanas adicionales

## 📊 Progreso del Curso

```text
✅ Módulos Básicos (1-3)     ████████████████████ 100%
✅ Módulos Intermedios (4-6) ████████████████████ 100%
✅ Módulos Avanzados (7-8)   ████████████████████ 100%
✅ Proyectos Prácticos       ██████████░░░░░░░░░░  50%
```

**Estado General**: **8/8 módulos principales completados** | **2/4 proyectos prácticos completados (alcance del curso)**

## 🛠️ Herramientas que Aprenderás

### 🐍 Python y Ecosistema

- Python 3.12+ con buenas prácticas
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

## � Pipeline de CI/CD Integrado

Este curso incluye un **pipeline completo de CI/CD** que garantiza la calidad del código en cada commit:

### 📊 8 Stages de Calidad

1. **🔍 Validate**: Estructura del curso + commits convencionales
2. **🎯 Lint**: Análisis de código (Python, JavaScript, Markdown)
3. **🧪 Test**: Tests unitarios, BDD y de módulos
4. **🔒 Security**: Análisis de seguridad y vulnerabilidades
5. **📦 Build**: Docker image + paquete distribuible
6. **🔗 Integration**: Tests cross-módulo y end-to-end
7. **📚 Documentation**: Validación y corrección ortográfica
8. **🚀 Deploy**: Validación final y despliegue

### ⚡ Ejecución Local

```bash
# Ejecutar todo el pipeline localmente
python scripts/run_pipeline_local.py

# Solo formateo rápido
black . && isort . && flake8
```

### 🛡️ Herramientas de Calidad Integradas

| Herramienta | Propósito | Configuración |
|-------------|-----------|---------------|
| **Black** | Formateo automático | `pyproject.toml` |
| **Flake8** | Análisis PEP8 | `.flake8` |
| **MyPy** | Verificación de tipos | `mypy.ini` |
| **Pylint** | Análisis completo | `.pylintrc` |
| **Bandit** | Seguridad Python | Automático |
| **ESLint** | JavaScript linting | `.eslintrc.js` |
| **Commitlint** | Commits convencionales | `.commitlintrc.js` |

📖 **[Ver Guía Completa de CI/CD](docs/CI_CD_GUIDE.md)** para configuración detallada

## �🔧 Troubleshooting Común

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

---

## 📊 Estado de la Documentación

**✅ DOCUMENTACIÓN 100% COMPLETA Y ACTUALIZADA**

- 📖 **11 READMEs** completamente actualizados (módulos 1-8 + proyectos + principal)
- 📊 **8 guías especializadas** en `docs/` (quickstart, navegación, estado, índice, rúbrica, CI/CD, gitlab branch protection, gitlab CI variables)
- 🔧 **8 scripts de verificación** funcionales (uno por módulo)
- ✅ **8 archivos de completitud** verificados
- 📦 **150+ dependencias** organizadas en requirements-master.txt + lockfiles `requirements.txt` por proyecto práctico
- 🎯 **1 proyecto completo** totalmente documentado (calculadora web)
- 🆕 **Scripts de inicialización automática** en **TODOS los módulos** (12 ubicaciones)
- 📜 **LICENSE (MIT)** y **CONTRIBUTING.md** en la raíz
- 🤖 **CI dual**: pipeline completo en GitLab + mirror reducido en GitHub Actions

### 🗺️ **Navegación Rápida de Documentación**

- **¿Nuevo en el curso?** → [Guía de Navegación](docs/NAVEGACION.md)  
- **¿Ver progreso actual?** → [Estado del Curso](docs/ESTADO_CURSO.md)
- **¿Buscar documentación específica?** → [Índice Completo](docs/INDICE_DOCUMENTACION.md)
- **¿Configurar entorno?** → Ejecutar [`scripts/setup_inicial.py`](scripts/setup_inicial.py)
- **🆕 ¿Iniciar un módulo?** → Ejecutar `python init_module.py` dentro del módulo

### 🚀 **¿Listo para Empezar?**

```bash
# 1. Configuración automática completa
python scripts/setup_inicial.py

# 2. Verificar que todo funcione
python -c "import sys; print(f'Python {sys.version}')"
git --version

# 3. ¡Comenzar con cualquier módulo!
cd 01-python-basico/

# 4. 🆕 ¡NUEVO! Script de inicialización automática
python init_module.py  # Verifica ambiente virtual automáticamente
```

💡 **¡NUEVO!** Cada módulo principal incluye `init_module.py` que:

- ✅ Verifica automáticamente si el ambiente virtual está activo
- 🔄 Te guía para activarlo si no está activo  
- 🚀 Te permite empezar a programar inmediatamente

---

## 🎉 ¡Felicidades por Llegar Hasta Aquí

**Has accedido a un curso de Python completamente implementado y documentado:**

- ✅ **8/8 módulos principales** completados y verificados (120/120 checks en evaluador)
- ✅ **2/4 proyectos prácticos** completados (alcance del curso); 03/04 planificados
- ✅ **Documentación profesional** completa y navegable (8 guías + LICENSE + CONTRIBUTING)
- ✅ **Setup automatizado** listo para usar
- ✅ **150+ herramientas** preconfiguradas
- ✅ **Tooling de infra**: 90 tests en `tests-infra/`, lockfiles drift check, Renovate, interrogate (docstrings ≥85%), pre-commit, CI dual GitLab + GitHub Actions

**¿Próximo paso?**

🚀 **[¡Comenzar con el Módulo 1!](01-python-basico/)** 🐍

---

## 🤝 Contribuir

¿Quieres mejorar el material? Lee la [guía de contribución](CONTRIBUTING.md)
para conocer el flujo de trabajo, las convenciones de commit y los checks
mínimos que tu cambio debe pasar.

## 📄 Licencia

Material publicado bajo la [Licencia MIT](LICENSE).

---

*Última actualización: 28 de abril de 2026 | Curso Python v2.1.0 - Configuración Automática Completa*
