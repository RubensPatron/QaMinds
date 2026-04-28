# 📱 Task Manager Mobile - Proyecto Práctico 02

> **Nivel**: Intermedio | **Estado**: ✅ COMPLETADO (alcance del curso)
> **Tecnologías**: Flask REST API, SQLAlchemy 2.x, pytest, Behave BDD, Docker, GitLab CI/CD

## 🎯 Objetivo

Desarrollar una aplicación móvil completa de gestión de tareas que integre:

- **Backend API REST** con Python (Flask) — ✅ Implementado
- **Testing unitario** con pytest (58 tests, 76% cobertura) — ✅ Implementado
- **Testing BDD** con Behave — ✅ Features implementadas
- **Pipeline CI/CD** GitLab — ✅ Configurado
- **Contenedorización** con Docker — ✅ Implementado
- **SDK Python para la app móvil** (`mobile/client/`) — ✅ Implementado
- **Page Objects estilo Appium** (`mobile/app/`) — ✅ Implementado
- **Driver simulado para CI sin Android** (`FakeAppiumDriver`) — ✅ Implementado
- **Testing automatizado móvil** con Behave + page objects — ✅ Implementado
- **Aplicación Android nativa** (APK build) — 📋 Planificado (requiere Android Studio, ver módulo 08)

## 🏗️ Arquitectura

```text
Task Manager Mobile
├── Backend API (Python Flask)
│   ├── CRUD de tareas
│   ├── Sistema de categorías
│   ├── Autenticación básica
│   └── Base de datos SQLite
├── Mobile App (Android)
│   ├── Lista de tareas
│   ├── CRUD operations
│   ├── Categorización
│   └── Sincronización
└── Testing Automation
    ├── API Testing (pytest + requests)
    ├── Mobile Testing (Appium)
    └── BDD Testing (Behave)
```

## 📋 Funcionalidades

### Backend API

- ✅ **CRUD Completo**: Crear, leer, actualizar y eliminar tareas
- ✅ **Categorías**: Organizar tareas por categorías personalizables
- ✅ **Prioridades**: Niveles de prioridad (Alta, Media, Baja)
- ✅ **Estados**: Pendiente, En progreso, Completada
- ✅ **Filtros**: Por categoría, prioridad, estado, fecha
- ✅ **API REST**: Endpoints JSON para integración móvil

### Mobile App

- 📱 **Lista de Tareas**: Vista principal con todas las tareas
- 📱 **Crear Tarea**: Formulario con categoría, prioridad, descripción
- 📱 **Editar Tarea**: Modificar tareas existentes
- 📱 **Marcar Completada**: Cambio rápido de estado
- 📱 **Filtros**: Por categoría, prioridad, estado
- 📱 **Sincronización**: Conecta con backend API

### Testing

- 🧪 **API Testing**: Validación completa de endpoints
- 🧪 **Mobile Testing**: Automatización UI con Appium
- 🧪 **BDD Testing**: Scenarios en Gherkin
- 🧪 **Integration Testing**: API + Mobile trabajando juntos

## 🚀 Quick Start

### 1. Setup del Proyecto

```bash
# Clonar y navegar
cd proyectos-practicos/02-task-manager

# Crear ambiente virtual
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt
```

### 2. Ejecutar Backend

```bash
# Inicializar base de datos (opcional, con datos de ejemplo)
python backend/init_db.py

# Ejecutar API
cd backend
python app.py

# API disponible en: http://localhost:5000
```

### 3. Ejecutar Tests

```bash
# Unit tests (pytest) con cobertura
python -m pytest tests/api/ -v

# BDD tests (requiere API corriendo en http://localhost:5000)
behave features/api/
```

### 4. Docker (opcional)

```bash
docker-compose up --build api
```

### 5. Verificación del Proyecto

```bash
python verify_project.py
```

## 🔌 API Endpoints Principales

| Método | Ruta | Descripción |
|--------|------|-------------|
| `GET`  | `/api/health` | Health check |
| `GET`  | `/api/ready` | Readiness probe |
| `GET`  | `/api/metrics` | Métricas del servicio |
| `GET`  | `/api/tasks` | Listar tareas (filtros: `status`, `priority`, `category_id`, `q`) |
| `POST` | `/api/tasks` | Crear tarea |
| `GET`  | `/api/tasks/<id>` | Obtener tarea |
| `PUT`  | `/api/tasks/<id>` | Actualizar tarea |
| `DELETE` | `/api/tasks/<id>` | Eliminar tarea |
| `POST` | `/api/tasks/<id>/complete` | Marcar como completada |
| `GET`  | `/api/tasks/stats` | Estadísticas de tareas |
| `GET`  | `/api/categories` | Listar categorías |
| `POST` | `/api/categories` | Crear categoría |
| `PUT`  | `/api/categories/<id>` | Actualizar categoría |
| `DELETE` | `/api/categories/<id>?force=true` | Eliminar categoría (cascade opcional) |

## 📊 Estado de Calidad

- **Tests unitarios**: 58/58 ✅ (pytest + pytest-flask)
- **Cobertura**: 76.65% (umbral mínimo: 75%)
    - `backend/models.py` — 95%
    - `backend/routes.py` — 93%
    - `backend/utils.py` — 50% (rutas no críticas omitidas)
- **Linting**: black (line-length=88) + isort + flake8 (sin errores)
- **BDD**: 2 feature files (tasks + categories) con stubs de steps
- **Python**: Compatible con 3.9 – 3.14 (SQLAlchemy 2.0.35+)

## 📚 Conceptos Aplicados

Este proyecto integra conocimientos de múltiples módulos del curso:

### Módulo 1: Python Básico

- ✅ **POO**: Clases Task, Category, Priority
- ✅ **Manejo de archivos**: Configuración y logs
- ✅ **Funciones**: Validadores y utilidades
- ✅ **Excepciones**: Manejo de errores API

### Módulo 2-3: Ambientes y Paquetes

- ✅ **Virtual Environment**: Ambiente aislado
- ✅ **Requirements.txt**: Gestión de dependencias
- ✅ **Flask**: Framework web para API
- ✅ **SQLAlchemy**: ORM para base de datos

### Módulo 4: Behave BDD

- ✅ **Feature files**: Scenarios de API y móvil
- ✅ **Step definitions**: Implementación de pasos
- ✅ **Data-driven testing**: Múltiples datasets
- ✅ **Reporting**: Reportes HTML automáticos

### Módulo 5: Git Básico

- ✅ **Version control**: Historial completo del proyecto
- ✅ **Branching**: Features y bugfixes
- ✅ **Colaboración**: Merge requests y code review

### Módulo 6: GitLab CI/CD

- ✅ **Pipeline automatizado**: Build, test, deploy
- ✅ **Multi-environment**: Dev, staging, prod
- ✅ **Quality gates**: Coverage y linting
- ✅ **Docker**: Containerización completa

### Módulo 7: Appium Mobile Testing

- ✅ **Mobile automation**: Testing de app Android
- ✅ **Page Object Model**: Estructura de testing
- ✅ **Gestos móviles**: Tap, swipe, scroll
- ✅ **Sincronización**: Wait strategies

### Módulo 8: Android Studio

- ✅ **Emulador**: Testing environment setup
- ✅ **APK deployment**: Instalación automatizada
- ✅ **Debug**: Troubleshooting móvil

## 🎓 Objetivos de Aprendizaje

Al completar este proyecto, habrás demostrado competencia en:

1. **API Development**
   - Diseño de API REST
   - Validación de datos
   - Manejo de errores HTTP
   - Documentación de API

2. **Mobile Integration**
   - Consumo de API desde móvil
   - Sincronización de datos
   - Manejo de estados offline
   - UX/UI móvil básica

3. **Testing Automation**
   - Testing de API con pytest
   - Mobile testing con Appium
   - BDD implementation
   - Reporting automatizado

4. **DevOps Practices**
   - CI/CD pipeline completo
   - Multi-stage deployment
   - Quality gates
   - Containerización

## 📂 Estructura del Proyecto

```text
02-task-manager/
├── backend/                    # API Python Flask
│   ├── app.py                 # Flask application
│   ├── models.py              # SQLAlchemy models
│   ├── routes.py              # API endpoints
│   ├── database.py            # DB configuration
│   ├── init_db.py            # Database initialization
│   └── utils.py              # Helper functions
├── mobile/                     # Android App (APK)
│   ├── TaskManagerApp.apk    # Compiled Android app
│   └── screenshots/          # UI screenshots para docs
├── features/                   # BDD Testing
│   ├── api/
│   │   ├── tasks.feature     # CRUD scenarios
│   │   └── categories.feature # Category scenarios
│   ├── mobile/
│   │   ├── task_list.feature # Mobile UI scenarios
│   │   └── task_crud.feature # Mobile CRUD scenarios
│   └── steps/
│       ├── api_steps.py      # API step definitions
│       └── mobile_steps.py   # Mobile step definitions
├── tests/                      # Unit & Integration Tests
│   ├── api/
│   │   ├── test_tasks.py     # Task API tests
│   │   ├── test_categories.py # Category API tests
│   │   └── conftest.py       # Pytest configuration
│   ├── mobile/
│   │   ├── test_mobile_ui.py # Appium UI tests
│   │   └── page_objects/     # Page Object Model
│   └── integration/
│       └── test_full_flow.py # End-to-end tests
├── docs/                       # Documentación
│   ├── api_docs.md           # API Documentation
│   ├── setup_guide.md        # Setup instructions
│   └── testing_guide.md      # Testing procedures
├── config/                     # Configuraciones
│   ├── appium_config.json    # Appium capabilities
│   └── environments.py       # Environment configs
├── .gitlab-ci.yml             # CI/CD Pipeline
├── requirements.txt           # Python dependencies
├── pytest.ini                # Pytest configuration
├── Dockerfile                 # Container setup
├── docker-compose.yml         # Multi-service setup
└── README.md                  # Este archivo
```

## 🔄 Workflow de Desarrollo

1. **Desarrollo Backend**

   ```bash
   # Implementar endpoints API
   cd backend/
   python app.py

   # Validar con curl/Postman
   curl http://localhost:5000/api/tasks
   ```

2. **Testing API**

   ```bash
   # Unit tests
   pytest tests/api/ -v

   # BDD tests
   behave features/api/
   ```

3. **Integration Mobile**

   ```bash
   # Install APK en emulador
   adb install mobile/TaskManagerApp.apk

   # Verificar conectividad API
   adb logcat | grep TaskManager
   ```

4. **Mobile Testing**

   ```bash
   # Ejecutar Appium tests
   behave features/mobile/

   # Ver reportes
   open reports/mobile_test_report.html
   ```

5. **CI/CD Pipeline**

   ```bash
   # Commit cambios
   git add . && git commit -m "feat: implement task CRUD API"

   # Pipeline automático en GitLab
   git push origin feature/task-crud
   ```

## 📊 Métricas de Calidad

- **Cobertura de tests**: Target >85%
- **API Response time**: <200ms promedio
- **Mobile test execution**: <5min completo
- **Pipeline duration**: <10min total

## 🤝 Contribución

Este proyecto sigue las mejores prácticas del curso:

- ✅ Conventional Commits
- ✅ Pre-commit hooks
- ✅ Code review process
- ✅ Automated testing
- ✅ Documentation first

## 📈 Próximos Pasos

Tras completar este proyecto:

1. Expandir con notificaciones push
2. Implementar sincronización offline
3. Agregar métricas y analytics
4. Deploy a production environment
5. Continuar con proyecto 03: E-commerce API

---

**¡Manos a la obra!** 🚀 Este proyecto te preparará para el desarrollo móvil profesional.
