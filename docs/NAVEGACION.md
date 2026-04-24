# 🗺️ Guía de Navegación - Curso de Python Completo

> **Acceso rápido a todos los módulos, proyectos y recursos del curso**

## 🚀 Inicio Rápido

👉 **¿Primera vez?** Abre [**docs/QUICKSTART.md**](docs/QUICKSTART.md) — de repo
clonado a primer check verde en ~15 minutos.

✅ **CONFIGURACIÓN AUTOMÁTICA DE AMBIENTE VIRTUAL**
El curso maneja todo automáticamente. ¡Solo ejecuta el setup!

```bash
# 1. Configurar entorno automáticamente (RECOMENDADO)
python scripts/setup_inicial.py

# 2. Si necesitas activar el ambiente después:
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Empezar con el primer módulo
cd 01-python-basico/
```

### 🧪 Evaluar tu progreso

El paquete [`evaluador/`](evaluador/) corre los `checks.py` de cada
módulo y reporta score, competencias y pistas de mejora:

```bash
python -m evaluador                      # todos los módulos
python -m evaluador 01-python-basico     # uno solo
python -m evaluador --json               # genera progreso.json
python -m evaluador --strict             # sale != 0 si falla (para CI)
```

Consulta [**docs/RUBRICA.md**](docs/RUBRICA.md) para ver pesos, categorías y
competencias.

---

## 📚 Índice de Módulos

### 🎓 **Nivel Básico** - Fundamentos (3.5 módulos)

| # | Módulo | Estado | Duración | Ir al Módulo |
|---|--------|--------|----------|--------------|
| 1 | [Python Básico](01-python-basico/) | ✅ | 1-2 semanas | 🐍 Sintaxis, OOP, archivos |
| 2 | [Ambientes Virtuales](02-ambientes-virtuales/) | ✅ | 3-5 días | 🔧 venv, conda, pipenv |
| 2.5 | [Pre-commit y Linting](02.5-pre-commit-y-linting/) | ✅ | 2-3 días | 🔍 Black, Flake8, MyPy |
| 3 | [Pip y Paquetes](03-pip-y-paquetes/) | ✅ | 3-5 días | 📦 PyPI, dependencias |

### 🧪 **Nivel Intermedio** - Testing y DevOps (3 módulos)

| # | Módulo | Estado | Duración | Ir al Módulo |
|---|--------|--------|----------|--------------|
| 4 | [Behave BDD](04-behave-bdd/) | ✅ | 1-2 semanas | 🥒 Gherkin, scenarios, data-driven |
| 5 | [Git Básico](05-git-basico/) | ✅ | 1 semana | 🌿 Control versiones, branches |
| 6 | [GitLab CI/CD](06-gitlab-cicd/) | ✅ | 1-2 semanas | 🔄 Pipelines, Docker, quality gates |

### 🚀 **Nivel Avanzado** - Mobile Testing (2 módulos)

| # | Módulo | Estado | Duración | Ir al Módulo |
|---|--------|--------|----------|--------------|
| 7 | [Appium Mobile Testing](07-appium-mobile-testing/) | ✅ | 2-3 semanas | 📱 Android, iOS, gestos, POM |
| 8 | [Android Studio](08-android-studio/) | ✅ | 1-2 semanas | 🛠️ Development, emulators, debug |

---

## 🎯 Proyectos Prácticos

### 📁 [Directorio de Proyectos](proyectos-practicos/)

| # | Proyecto | Nivel | Estado | Tecnologías | Ir al Proyecto |
|---|----------|-------|--------|-------------|----------------|
| 1 | [Calculadora Web](proyectos-practicos/01-calculadora-web/) | Básico | ✅ COMPLETO | Flask, BDD, CI/CD, Docker | 🧮 Full-stack app |
| 2 | [Task Manager](proyectos-practicos/02-task-manager/) | Intermedio | ⚠️ BACKEND COMPLETO (mobile pendiente) | Android, Backend API, Appium | 📱 Mobile + API |
| 3 | [E-commerce API](proyectos-practicos/03-ecommerce-api/) | Avanzado | 📋 PLANIFICADO | FastAPI, PostgreSQL, K8s | 🛒 Enterprise API |
| 4 | [Game Testing Suite](proyectos-practicos/04-game-testing-suite/) | Experto | 📋 PLANIFICADO | Unity, Device Farm, Analytics | 🎮 Testing suite |

---

## 📖 Documentación Clave

### 📄 Documentos Principales

- 📋 **[README Principal](README.md)** - Visión general del curso
- 📊 **[Estado del Curso](docs/ESTADO_CURSO.md)** - Progreso detallado y logros
- ⚙️ **[Setup Inicial](scripts/setup_inicial.py)** - Script de configuración automática
- 📦 **[Requirements Master](requirements-master.txt)** - Todas las dependencias

### 📚 Por Módulo

- 📖 Cada módulo tiene su **README.md** con objetivos y contenido
- ✅ `python -m evaluador <modulo>` — verificación automática de completitud
- 🔧 **verificar_modulo.py** - Scripts de verificación específicos por módulo
- 📊 **reporte_verificacion.json** - Estado detallado

---

## 🛠️ Herramientas y Configuración

### 🔧 Setup Automatizado

```bash
# 1. Ejecutar configuración completa
python scripts/setup_inicial.py

# 2. Verificar módulo específico
cd 01-python-basico/
python verificar_modulo.py

# 3. 🆕 Inicializar módulo (verifica ambiente virtual)
python init_module.py
```

**🆕 Script `init_module.py` disponible en todos los módulos:**

- ✅ Verifica que el ambiente virtual esté activo
- 🔄 Te guía para activarlo si no está activo
- 🚀 Te permite empezar inmediatamente

### 📦 Dependencias por Categoría

- **🔍 Calidad**: black, flake8, mypy, bandit, pre-commit
- **🧪 Testing**: pytest, behave, selenium, appium-python-client
- **🌐 Web**: flask, fastapi, requests, gunicorn
- **📱 Mobile**: appium-python-client, pure-python-adb
- **🐳 DevOps**: docker, docker-compose, python-gitlab
- **📊 Analysis**: pandas, matplotlib, coverage

---

## 🎯 Rutas de Aprendizaje

### 🆕 **Para Principiantes**

```text
01 → 02 → 02.5 → 03 → 04 → 05 → 06 → 07 → 08 → Proyectos
```

*Estimación: 10-14 semanas*

### ⚡ **Para Desarrolladores Experimentados**

```text
01 (repaso) → 02.5 → 04 → 06 → 07 → 08 → Proyectos
```

*Estimación: 6-8 semanas*

### 🎯 **Especialización Testing**

```text
01 → 04 → 06 → 07 → 08 → Proyectos (enfoque testing)
```

*Estimación: 8-10 semanas*

### 🚀 **Especialización DevOps**

```text
01 → 02 → 02.5 → 05 → 06 → Proyectos (enfoque CI/CD)
```

*Estimación: 6-8 semanas*

---

## 📞 Enlaces Útiles

### 🔗 Recursos Externos

- [Python.org Documentation](https://docs.python.org/)
- [Behave Documentation](https://behave.readthedocs.io/)
- [Appium Documentation](http://appium.io/docs/)
- [GitLab CI/CD Docs](https://docs.gitlab.com/ee/ci/)
- [Flask Documentation](https://flask.palletsprojects.com/)

### 🏆 Herramientas Recomendadas

- **IDE**: VS Code, PyCharm
- **Terminal**: Windows Terminal, iTerm2
- **Git GUI**: GitKraken, SourceTree
- **Docker**: Docker Desktop
- **Mobile**: Android Studio, Xcode

---

## 🎯 Objetivos por Perfil

### 👨‍💻 **QA Automation Engineer**

**Módulos clave**: 4, 6, 7, 8 + Proyectos 1, 2
**Tiempo**: 8-10 semanas
**Salida**: Portfolio con testing automatizado web y móvil

### 🔧 **DevOps Engineer**

**Módulos clave**: 2, 2.5, 5, 6 + Proyecto 1
**Tiempo**: 6-8 semanas  
**Salida**: CI/CD pipelines, containerización, automation

### 📱 **Mobile Test Engineer**

**Módulos clave**: 7, 8 + Proyectos 2, 4
**Tiempo**: 6-8 semanas
**Salida**: Expertise en testing móvil con Appium

### 🌐 **Full-Stack Developer**

**Módulos clave**: Todos + Proyectos 1, 3
**Tiempo**: 10-12 semanas
**Salida**: Web apps completas con testing

---

## ✅ Lista de Verificación

### 📋 Antes de Empezar

- [ ] Python 3.9+ instalado
- [ ] Git configurado
- [ ] Editor/IDE preparado
- [ ] Ejecutado `scripts/setup_inicial.py`

### 📋 Por Módulo

- [ ] Leer README del módulo
- [ ] Completar ejercicios
- [ ] Ejecutar `verificar_modulo.py`
- [ ] Ejecutar `python -m evaluador <modulo>` hasta obtener 100/100

### 📋 Proyectos

- [ ] Revisar requisitos previos
- [ ] Configurar entorno específico
- [ ] Implementar funcionalidades
- [ ] Ejecutar tests completos
- [ ] Documentar y deployar

---

## 🎉 ¡Comenzar Ahora

**¿Nuevo en el curso?** → [Módulo 1: Python Básico](01-python-basico/)

**¿Configurar entorno?** → Ejecutar `python scripts/setup_inicial.py`

**¿Ver progreso?** → [Estado del Curso](docs/ESTADO_CURSO.md)

**¿Proyecto práctico?** → [Calculadora Web](proyectos-practicos/01-calculadora-web/)

---

*Última actualización: 24 de abril de 2026 | Versión del curso: 2.1.0*
