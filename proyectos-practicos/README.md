# 🎯 Proyectos Prácticos Integrados

> **Estado**: 🎯 **2/4 proyectos iniciados** (1 totalmente funcional + 1 con backend completo) - Portfolio en construcción
> **Progreso**: 40% acumulado | Calculadora Web 100%, Task Manager 60% (backend), 2 proyectos por implementar

## 📖 Objetivos

- ✅ Integrar todas las tecnologías aprendidas en proyectos reales
- ✅ Aplicar buenas prácticas de desarrollo y testing
- ✅ Crear portfolios de código demostrable
- ✅ Prepararse para proyectos profesionales
- 🏁 Demostrar competencia técnica completa

## 🚀 Estructura de Proyectos

Cada proyecto incluye:

- ✅ **Código Python** con buenas prácticas
- ✅ **Ambiente virtual** configurado
- ✅ **Testing BDD** con Behave
- ✅ **Control de versiones** con Git
- ✅ **CI/CD pipeline** en GitLab
- ✅ **Testing móvil** con Appium (cuando aplique)
- ✅ **Documentación** completa

## 📋 Lista de Proyectos - Estado Actual

### 1. 🧑‍💻 Calculadora Web (Nivel Básico) ✅ **COMPLETADO**

**Tecnologías**: Flask, Behave, GitLab CI/CD, Docker

**Estado**: ✅ **PROYECTO COMPLETADO** - Totalmente funcional y deployable

**Descripción**: Aplicación web de calculadora con interfaz HTML moderna y API REST completa.

**Features Implementadas**:

- ✅ Operaciones básicas (suma, resta, multiplicación, división)
- ✅ Operaciones avanzadas (potencias, raíz cuadrada, porcentajes)
- ✅ Interfaz web responsive con JavaScript interactivo
- ✅ API REST completa para integraciones
- ✅ Historial de operaciones con persistencia
- ✅ Testing BDD completo con Behave + Selenium
- ✅ Tests unitarios con pytest (85%+ cobertura)
- ✅ Pipeline CI/CD automatizado
- ✅ Containerización con Docker
- ✅ Documentación profesional completa

**Estructura**:

```text
calculadora-web/
├── src/
│   ├── app.py              # Flask application
│   ├── calculator.py       # Lógica de cálculo
│   └── templates/
│       └── index.html      # Interfaz web
├── features/
│   ├── calculator.feature  # Scenarios BDD
│   └── steps/
│       ├── web_steps.py    # Steps para web
│       └── api_steps.py    # Steps para API
├── tests/
│   └── unit/              # Tests unitarios
├── .gitlab-ci.yml         # Pipeline CI/CD
├── requirements.txt       # Dependencias
├── Dockerfile             # Container setup
└── README.md              # Documentación
```

### 2. 📱 Task Manager Mobile (Nivel Intermedio) 🚧 **EN PLANIFICACIÓN**

**Tecnologías**: Android App, Python Backend, Appium, Behave

**Estado**: 📋 **PLANIFICADO** - Próximo proyecto a implementar

**Descripción**: Aplicación móvil de gestión de tareas con backend Python.

**Features Planificadas**:

- 📋 CRUD de tareas (crear, leer, actualizar, eliminar)
- 📋 Categorías y prioridades
- 📋 Sincronización con backend
- 📋 Notificaciones push
- 📋 Testing móvil con Appium

**Estructura**:

```text
task-manager/
├── backend/
│   ├── api/
│   │   ├── app.py          # Flask/FastAPI backend
│   │   ├── models.py       # Modelos de datos
│   │   └── routes.py       # Endpoints API
│   └── database/
│       └── init.sql        # Base de datos inicial
├── mobile/
│   └── TaskManager/        # Proyecto Android Studio
├── features/
│   ├── api/
│   │   └── tasks_api.feature
│   └── mobile/
│       └── task_mobile.feature
├── tests/
│   ├── appium/            # Tests móviles
│   └── api/               # Tests API
└── .gitlab-ci.yml         # Pipeline completo
```

### 3. 🛍️ E-commerce API (Nivel Avanzado) 📋 **PLANIFICADO**

**Tecnologías**: FastAPI, PostgreSQL, Docker, Comprehensive Testing

**Estado**: 📋 **PLANIFICADO** - Proyecto avanzado pendiente

**Descripción**: API completa de e-commerce con todas las funcionalidades típicas.

**Features Planificadas**:

- 📋 Gestión de usuarios y autenticación JWT
- 📋 Catálogo de productos con categorías
- 📋 Carrito de compras y checkout
- 📋 Procesamiento de pagos (simulado)
- 📋 Sistema de reviews y ratings
- Panel de administración

**Estructura**:

```text
ecommerce-api/
├── src/
│   ├── auth/              # Autenticación
│   ├── products/          # Gestión de productos
│   ├── orders/            # Pedidos
│   ├── payments/          # Procesamiento de pagos
│   └── database/          # Configuración BD
├── features/
│   ├── authentication.feature
│   ├── products.feature
│   ├── orders.feature
│   └── payments.feature
├── tests/
│   ├── unit/
│   ├── integration/
│   └── performance/
├── docker/
│   ├── Dockerfile
│   └── docker-compose.yml
└── deployment/
    └── kubernetes/        # Deploy en K8s
```

### 4. 🎮 Game Testing Suite (Nivel Experto)

**Tecnologías**: Unity Game + Python Testing + Mobile + Web

**Descripción**: Suite completa de testing para videojuego multiplataforma.

**Features**:

- Testing automatizado de gameplay
- Testing de UI/UX
- Testing de performance
- Testing multiplayer
- Testing en múltiples dispositivos
- Reporting avanzado

**Estructura**:

```text
game-testing-suite/
├── game/
│   └── UnityProject/      # Juego Unity
├── testing/
│   ├── mobile/
│   │   └── appium_tests/  # Tests móviles
│   ├── web/
│   │   └── selenium_tests/ # Tests web
│   └── performance/
│       └── load_tests/    # Tests de carga
├── features/
│   ├── gameplay.feature
│   ├── ui_ux.feature
│   └── performance.feature
├── infrastructure/
│   ├── device_farm/       # Farm de dispositivos
│   └── monitoring/        # Monitoreo
└── reports/
    └── dashboard/         # Dashboard de métricas
```

## 🛠️ Configuración Base para Proyectos

### requirements.txt Template

```txt
# Web Framework
flask>=2.3.0
fastapi>=0.68.0
uvicorn>=0.15.0

# Database
sqlalchemy>=1.4.0
psycopg2-binary>=2.9.0
alembic>=1.7.0

# Testing
pytest>=7.0.0
pytest-cov>=4.0.0
behave>=1.2.6
requests>=2.28.0

# Mobile Testing
appium-python-client>=2.6.0
selenium>=4.0.0

# Development
black>=22.0.0
flake8>=5.0.0
mypy>=0.991
pre-commit>=2.20.0

# Documentation
sphinx>=5.0.0
```

### .gitlab-ci.yml Template

```yaml
stages:
  - validate
  - test
  - security
  - build
  - deploy

variables:
  PYTHON_VERSION: "3.9"
  PIP_CACHE_DIR: "$CI_PROJECT_DIR/.cache/pip"

cache:
  key: ${CI_COMMIT_REF_SLUG}
  paths:
    - .cache/pip/
    - venv/

.python_setup: &python_setup
  image: python:${PYTHON_VERSION}
  before_script:
    - python -V
    - pip install -r requirements.txt

unit_tests:
  <<: *python_setup
  stage: test
  script:
    - pytest tests/ -v --cov=src --junitxml=junit.xml
  artifacts:
    reports:
      junit: junit.xml

behave_tests:
  <<: *python_setup
  stage: test
  script:
    - behave features/ -f junit -o behave_junit.xml
  artifacts:
    reports:
      junit: behave_junit.xml

mobile_tests:
  image: appium/appium
  stage: test
  services:
    - docker:dind
  script:
    - behave features/mobile/ -f junit -o mobile_junit.xml
  artifacts:
    reports:
      junit: mobile_junit.xml
  allow_failure: true
```

### Docker Configuration

```dockerfile
# Multi-stage build
FROM python:3.12-slim as builder

WORKDIR /app
COPY requirements.txt .
RUN pip install --user -r requirements.txt

FROM python:3.12-slim

WORKDIR /app
COPY --from=builder /root/.local /root/.local
COPY src/ ./src/

ENV PATH=/root/.local/bin:$PATH
CMD ["python", "-m", "src.main"]
```

## 📊 Metodología de Desarrollo

### 1. Planning

- [ ] Definir requirements funcionales
- [ ] Crear user stories
- [ ] Diseñar arquitectura básica
- [ ] Planificar sprints/iteraciones

### 2. Setup

- [ ] Crear repositorio en GitLab
- [ ] Configurar ambiente virtual
- [ ] Setup inicial de CI/CD
- [ ] Configurar herramientas de desarrollo

### 3. Development Cycle

```text
Feature Branch → Develop → Write BDD Tests →
Implement Code → Unit Tests → Code Review →
Merge → CI/CD Pipeline → Deploy
```

### 4. Testing Strategy

- **Unit Tests**: Cada función/método
- **Integration Tests**: Interacciones entre componentes
- **BDD Tests**: Scenarios de usuario final
- **Mobile Tests**: Flujos en dispositivos móviles
- **API Tests**: Endpoints y contratos
- **Performance Tests**: Carga y estrés

## 📈 Métricas y KPIs

### Code Quality

- **Cobertura de tests**: >90%
- **Complejidad ciclomática**: <10
- **Code duplication**: <5%
- **Technical debt**: <1 día

### Pipeline Performance

- **Build time**: <10 minutos
- **Test execution**: <15 minutos
- **Deploy time**: <5 minutos
- **Pipeline success rate**: >95%

## 🎯 Evaluación de Proyectos

### Criterios de Evaluación (100 puntos)

#### Funcionalidad (30 puntos)

- [ ] Todos los requirements implementados (15 pts)
- [ ] Manejo de errores apropiado (8 pts)
- [ ] Interfaz de usuario intuitiva (7 pts)

#### Calidad de Código (25 puntos)

- [ ] Código limpio y legible (8 pts)
- [ ] Buenas prácticas Python (8 pts)
- [ ] Documentación apropiada (9 pts)

#### Testing (25 puntos)

- [ ] Cobertura de tests >85% (10 pts)
- [ ] BDD scenarios completos (8 pts)
- [ ] Mobile testing funcional (7 pts)

#### DevOps (20 puntos)

- [ ] CI/CD pipeline funcional (12 pts)
- [ ] Docker containerization (8 pts)

---

## 📊 Estado Actual del Portfolio

### 🎯 Progreso General

```text
✅ Proyecto 1: Calculadora Web    ████████████████████ 100%
🚧 Proyecto 2: Task Manager       ████████████░░░░░░░░  60% (backend completo)
📋 Proyecto 3: E-commerce API     ▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒   0%
📋 Proyecto 4: Game Testing       ▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒   0%
```

**Portfolio Completado**: 40% acumulado (1/4 totalmente funcional, 2/4 iniciados)

### 🏆 Logros Desbloqueados

- ✅ **Full-Stack Web Development**: Flask + JavaScript + HTML/CSS
- ✅ **API REST Completa**: Endpoints, validación, documentación
- ✅ **Testing Profesional**: BDD + Unit tests + Integration tests
- ✅ **DevOps Pipeline**: CI/CD + Docker + Quality gates
- ✅ **Documentación Técnica**: READMEs, API docs, user guides

### 🎯 Competencias Demostradas

- **Backend Development**: Flask, Python, API design
- **Frontend Development**: JavaScript, HTML5, CSS3, responsive design
- **Quality Assurance**: Behave BDD, Selenium, pytest
- **DevOps Engineering**: GitLab CI/CD, Docker, automation
- **Project Management**: Requirements, planning, documentation

---

## 🚀 Próximos Pasos

### 🎯 Inmediato (Próximas 2 semanas)

1. **Implementar Task Manager Mobile**
   - Backend API con FastAPI
   - App Android con Kotlin
   - Testing con Appium
   - Integración CI/CD

### 📋 Medio Plazo (1-2 meses)

2. **Desarrollar E-commerce API**
   - Arquitectura microservicios
   - Base de datos PostgreSQL
   - Autenticación JWT
   - Deploy en Kubernetes

3. **Crear Game Testing Suite**
   - Unity game development
   - Device farm setup  
   - Performance analytics
   - Advanced reporting

### 🏁 Objetivos de Portfolio Completo

- **4/4 proyectos implementados**
- **Competencia técnica demostrada** en múltiples dominios
- **Portfolio profesional** listo para entrevistas
- **Experiencia práctica** con tecnologías industry-standard

---

## 📞 Recursos y Soporte

### 📚 Documentación de Referencia

- [Calculadora Web - Documentación Completa](01-calculadora-web/README.md)
- [Flask Official Docs](https://flask.palletsprojects.com/)
- [Behave BDD Framework](https://behave.readthedocs.io/)
- [GitLab CI/CD Guide](https://docs.gitlab.com/ee/ci/)

### 🛠️ Herramientas Recomendadas

- **Development**: VS Code, PyCharm Professional
- **Testing**: Postman, Selenium IDE, Appium Inspector
- **DevOps**: Docker Desktop, GitLab Runner
- **Mobile**: Android Studio, Xcode, Firebase Console

### 🎓 Certificaciones Sugeridas

- AWS Certified Developer Associate
- Google Associate Android Developer
- Certified Kubernetes Application Developer (CKAD)
- ISTQB Certified Tester Foundation Level

---

## ✨ ¡Felicidades por el Progreso Alcanzado

Has completado exitosamente el **primer proyecto profesional** del curso.

**La Calculadora Web** demuestra competencia en:

- ✅ Desarrollo full-stack completo
- ✅ Testing automatizado profesional  
- ✅ Pipelines DevOps funcionales
- ✅ Documentación y deployment

**¡Continúa con esta momentum hacia el siguiente proyecto!** 🚀

---

*Última actualización: 28 de abril de 2026 | Estado: 2/4 proyectos iniciados (1 completo, 1 backend completo)*

- [ ] CI/CD pipeline funcional (10 pts)
- [ ] Git history limpio (5 pts)
- [ ] Deployment automatizado (5 pts)

## 🚀 Roadmap de Proyectos

### Semana 1-2: Calculadora Web

- Setup básico y desarrollo
- Testing BDD implementado
- CI/CD básico funcionando

### Semana 3-4: Task Manager Mobile

- Backend API completo
- App móvil básica
- Testing móvil con Appium

### Semana 5-6: E-commerce API

- API completa con autenticación
- Testing comprehensive
- Deployment en contenedores

### Semana 7-8: Game Testing Suite

- Suite completa de testing
- Múltiples plataformas
- Dashboard de métricas

## 📚 Recursos Adicionales

### Templates y Boilerplates

- **Flask Starter**: Template básico con autenticación
- **FastAPI Template**: API moderna con async
- **Mobile Test Suite**: Base para testing móvil
- **DevOps Templates**: CI/CD para diferentes casos

### Herramientas Recomendadas

- **Poetry**: Para gestión avanzada de dependencias
- **Pre-commit**: Hooks de calidad de código
- **SonarQube**: Análisis estático de código
- **Grafana**: Dashboard de métricas

## ⏱️ Tiempo Estimado Total: 6-8 semanas

---

**¡Listos para construir proyectos profesionales!** 🏆
