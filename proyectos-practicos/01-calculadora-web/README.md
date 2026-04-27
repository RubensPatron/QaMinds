# 🧮 Calculadora Web - Proyecto Integrador

[![Python](https://img.shields.io/badge/Python-3.9–3.14-blue.svg)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-2.3+-green.svg)](https://flask.palletsprojects.com/)
[![Testing](https://img.shields.io/badge/Testing-Pytest%20%2B%20BDD-orange.svg)](https://pytest.org)
[![Coverage](https://img.shields.io/badge/Coverage-82%25-brightgreen.svg)](https://coverage.readthedocs.io/)
[![Docker](https://img.shields.io/badge/Docker-Enabled-blue.svg)](https://docker.com)
[![CI/CD](https://img.shields.io/badge/CI%2FCD-GitLab-orange.svg)](https://gitlab.com)

> **Estado**: ✅ Completado y funcional | **Tests**: 33/33 (82% cobertura)
>
> **Calculadora Web Completa** - Una aplicación web moderna que integra todas las tecnologías aprendidas: Flask, BDD con Behave, testing con pytest, CI/CD con GitLab, y containerización con Docker.

## 📋 Descripción

Este proyecto es una calculadora web completa que demuestra las mejores prácticas de desarrollo de software, incluyendo:

- ✨ **Frontend moderno** con interfaz responsiva y interactiva
- 🚀 **Backend robusto** con API REST completa
- 🧪 **Testing exhaustivo** con cobertura del 82%
- 🔄 **CI/CD automatizado** con GitLab
- 🐳 **Containerización** con Docker
- 📊 **Monitoreo y métricas** integrados

## 🎯 Características Principales

### 🧮 Funcionalidades de Calculadora

- ➕ Operaciones básicas: suma, resta, multiplicación, división
- 🔢 Operaciones avanzadas: potencias, raíz cuadrada, porcentajes
- 📱 Interfaz responsiva y amigable
- ⌨️ Soporte para atajos de teclado
- 📝 Historial de operaciones con exportación

### 🔧 Características Técnicas

- 🌐 API REST documentada con OpenAPI
- 🔒 Validación y manejo de errores robusto
- 💾 Persistencia de sesiones
- 🎨 Templates con Jinja2 y Bootstrap 5
- 🔍 Health checks y monitoreo
- 🏗️ Arquitectura modular y escalable

### 🧪 Testing y Calidad

- ✅ Tests unitarios con pytest
- 🎭 Tests de integración con Selenium
- 📝 BDD con Behave y Gherkin
- 📊 Cobertura de código: 82% (umbral mínimo 80%)
- 🔍 Análisis estático con flake8, black, mypy
- 🔐 Análisis de seguridad con bandit

## 🚀 Inicio Rápido

### 📋 Prerrequisitos

```bash
# Python 3.12 o superior
python --version

# Git
git --version

# Docker (opcional)
docker --version
```

### 🛠️ Instalación Local

1. **Clonar el repositorio**

   ```bash
   git clone <repository-url>
   cd calculadora-web
   ```

2. **Crear entorno virtual**

   ```bash
   python -m venv venv
   source venv/bin/activate  # En Windows: venv\Scripts\activate
   ```

3. **Instalar dependencias**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configurar variables de entorno**

   ```bash
   cp .env.example .env
   # Editar .env con tus configuraciones
   ```

5. **Ejecutar la aplicación**

   ```bash
   cd src
   python app.py
   ```

6. **Abrir en navegador**

   ```text
   http://localhost:5000
   ```

### 🐳 Instalación con Docker

```bash
# Construcción y ejecución rápida
docker-compose up -d app

# Para desarrollo con auto-reload
docker-compose --profile development up -d app-dev

# Para ejecutar tests
docker-compose --profile testing up tests
```

## 📁 Estructura del Proyecto

```text
calculadora-web/
├── src/                          # Código fuente principal
│   ├── app.py                    # Aplicación Flask principal
│   ├── calculator.py             # Lógica de calculadora
│   ├── templates/                # Templates HTML
│   │   ├── base.html            # Template base
│   │   ├── index.html           # Página principal
│   │   ├── history.html         # Página de historial
│   │   ├── 404.html             # Página de error 404
│   │   └── 500.html             # Página de error 500
│   └── static/                   # Archivos estáticos
│       └── js/
│           └── calculator.js     # JavaScript frontend
│
├── tests/                        # Tests unitarios
│   ├── __init__.py
│   └── test_calculator.py        # Suite completa de tests
│
├── features/                     # Tests BDD con Behave
│   ├── calculator_api.feature    # Scenarios API
│   ├── calculator_web.feature    # Scenarios Web
│   ├── environment.py            # Configuración BDD
│   └── steps/                    # Step definitions
│       ├── api_steps.py         # Steps para API
│       └── web_steps.py         # Steps para Web
│
├── .gitlab-ci.yml               # Pipeline CI/CD
├── Dockerfile                   # Multi-stage Docker build
├── docker-compose.yml           # Orquestación de servicios
├── pytest.ini                  # Configuración pytest
├── requirements.in              # Deps directas (humano, edita aqui)
├── requirements.txt             # Lockfile generado por pip-compile
├── .env.example                 # Variables de entorno ejemplo
└── README.md                    # Este archivo
```

## 🔧 API REST

### 📋 Endpoints Principales

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| `GET` | `/` | Página principal |
| `GET` | `/history` | Página de historial |
| `POST` | `/api/calculate` | Realizar cálculo |
| `GET` | `/api/history` | Obtener historial |
| `DELETE` | `/api/history` | Limpiar historial |
| `GET` | `/api/health` | Health check |

### 📝 Ejemplo de Uso de API

```bash
# Realizar suma
curl -X POST http://localhost:5000/api/calculate \
  -H "Content-Type: application/json" \
  -d '{"operation": "add", "a": 5, "b": 3}'

# Respuesta
{
  "result": 8,
  "operation": "add",
  "expression": "5 + 3 = 8",
  "timestamp": "2024-01-15T10:30:00.123456"
}

# Obtener historial
curl http://localhost:5000/api/history

# Health check
curl http://localhost:5000/api/health
```

### 🔢 Operaciones Soportadas

- `add`: Suma
- `subtract`: Resta  
- `multiply`: Multiplicación
- `divide`: División
- `power`: Potencia
- `square_root`: Raíz cuadrada
- `percentage`: Porcentaje

## 🧪 Testing

### ✅ Tests Unitarios

```bash
# Ejecutar todos los tests
pytest

# Con cobertura
pytest --cov=src --cov-report=html

# Tests específicos
pytest tests/test_calculator.py -v

# Marcadores específicos
pytest -m "unit" -v
pytest -m "api" -v
```

### 🎭 Tests de Integración (BDD)

```bash
# Instalar Chrome/Chromium para Selenium
# Ubuntu/Debian: sudo apt-get install chromium-browser
# MacOS: brew install chromium
# Windows: Descargar desde Chrome website

# Ejecutar tests BDD
behave features/

# Tests específicos
behave features/calculator_api.feature
behave features/calculator_web.feature

# Solo smoke tests
behave --tags=@smoke
```

### 📊 Métricas de Calidad

```bash
# Análisis de código
black --check src/ tests/
isort --check-only src/ tests/
flake8 src/ tests/
mypy src/

# Análisis de seguridad
bandit -r src/

# Cobertura de tests
coverage run -m pytest
coverage report
coverage html
```

## 🔄 CI/CD Pipeline

El proyecto incluye un pipeline completo de CI/CD con GitLab:

### 🏗️ Stages del Pipeline

1. **🔍 Validate** - Validación de sintaxis y dependencias
2. **🧪 Test** - Tests unitarios, integración y API
3. **🔒 Security** - Análisis de seguridad y dependencias
4. **📦 Build** - Construcción de imágenes Docker
5. **🚀 Deploy** - Despliegue a staging/producción
6. **📊 Monitoring** - Smoke tests y monitoreo

### ⚙️ Configuración CI/CD

```yaml
# Ejemplo de configuración en .gitlab-ci.yml
stages:
  - validate
  - test
  - security
  - build
  - deploy
  - monitoring

test:unit:
  stage: test
  script:
    - pytest --cov=src --cov-report=xml
  coverage: '/TOTAL.*\s+(\d+%)$/'
```

## 🐳 Docker

### 🏗️ Multi-Stage Build

```bash
# Construcción para producción
docker build --target production -t calculadora-web:prod .

# Construcción para desarrollo
docker build --target development -t calculadora-web:dev .

# Construcción para testing
docker build --target testing -t calculadora-web:test .
```

### 🔧 Docker Compose Profiles

```bash
# Desarrollo
docker-compose --profile development up -d

# Testing completo
docker-compose --profile testing --profile integration up

# Producción con monitoreo
docker-compose --profile production --profile monitoring up -d

# Load testing
docker-compose --profile load-testing up locust
```

## 📊 Monitoreo y Métricas

### 🩺 Health Checks

```bash
# Health check de aplicación
curl http://localhost:5000/api/health

# Métricas básicas
curl http://localhost:5000/metrics  # Si está habilitado
```

### 📈 Dashboards

- **Grafana**: `http://localhost:3000` (admin/admin123)
- **Prometheus**: `http://localhost:9090`
- **Load Testing**: `http://localhost:8089`

## 🔧 Desarrollo

### 🛠️ Setup de Desarrollo

```bash
# Instalar dependencias de desarrollo
pip install -r requirements.txt
pip install pytest black flake8 isort mypy

# Pre-commit hooks (recomendado)
pre-commit install

# Variables de entorno para desarrollo
export FLASK_ENV=development
export FLASK_DEBUG=True
```

### 📝 Convenciones de Código

- **Formato**: Black (88 caracteres)
- **Linting**: Flake8
- **Imports**: isort
- **Tipos**: mypy
- **Documentación**: Google docstring style

### 🔄 Flujo de Desarrollo

1. Crear branch desde `develop`
2. Implementar funcionalidad
3. Escribir tests
4. Ejecutar suite de calidad
5. Crear merge request
6. Pipeline automático
7. Code review
8. Merge a `develop`

## 🚀 Despliegue

### 🌍 Despliegue en Producción

```bash
# Usando Docker
docker run -d \
  --name calculadora-web \
  -p 80:5000 \
  --env-file .env.production \
  calculadora-web:latest

# Con docker-compose
docker-compose --profile production up -d
```

### ⚙️ Variables de Entorno Importantes

```bash
# Producción
FLASK_ENV=production
SECRET_KEY=your-super-secret-production-key
DEBUG=False

# Base de datos (si se implementa)
DATABASE_URL=postgresql://user:pass@host:5432/db

# Monitoreo
SENTRY_DSN=your-sentry-dsn
NEW_RELIC_LICENSE_KEY=your-key
```

## 🤝 Contribución

### 📋 Guía para Contribuir

1. Fork el proyecto
2. Crear branch de feature (`git checkout -b feature/nueva-funcionalidad`)
3. Commit cambios (`git commit -am 'Agregar nueva funcionalidad'`)
4. Push al branch (`git push origin feature/nueva-funcionalidad`)
5. Crear Pull Request

### ✅ Checklist para Pull Requests

- [ ] Tests pasan localmente
- [x] Cobertura de código ≥ 80%
- [ ] Código formateado con Black
- [ ] Sin warnings de flake8
- [ ] Documentación actualizada
- [ ] Changelog actualizado

## 📈 Roadmap

### 🔮 Próximas Funcionalidades

- [ ] 💾 Persistencia con base de datos
- [ ] 👥 Sistema de usuarios
- [ ] 📱 PWA (Progressive Web App)
- [ ] 🔐 Autenticación OAuth
- [ ] 📊 Analytics avanzados
- [ ] 🌐 Internacionalización (i18n)
- [ ] 🎨 Temas personalizables
- [ ] 📋 Calculadora científica
- [ ] 💰 Calculadora financiera
- [ ] 📐 Calculadora de conversiones

## 🐛 Troubleshooting

### ❓ Problemas Comunes

**Error: Puerto 5000 ocupado**

```bash
# Encontrar proceso usando el puerto
lsof -ti:5000
# Terminar proceso
kill -9 $(lsof -ti:5000)
```

**Error: Selenium no encuentra ChromeDriver**

```bash
# Instalar webdriver-manager
pip install webdriver-manager
# O descargar manualmente ChromeDriver
```

**Error: Tests BDD fallan**

```bash
# Asegúrate de que la aplicación esté corriendo
python src/app.py &
# Luego ejecuta tests
behave features/
```

## 📞 Soporte

### 🆘 Obtener Ayuda

- 📚 **Documentación**: Ver este README y código fuente
- 🐛 **Issues**: Crear issue en GitLab/GitHub
- 💬 **Discusiones**: Usar foro de discusiones
- 📧 **Email**: contacto@ejemplo.com

### 🏷️ Versiones

- **v1.0.0** - Release inicial con funcionalidades básicas
- **v1.1.0** - Agregada interfaz web completa
- **v1.2.0** - Implementado CI/CD y Docker
- **v1.3.0** - Agregadas métricas y monitoreo

## 📄 Licencia

Este proyecto está licenciado bajo la Licencia MIT - ver el archivo [LICENSE](../../LICENSE) para detalles.

## 👨‍💻 Autor

Desarrollado como proyecto educativo para demostrar integración completa de tecnologías web modernas.

---

## 🙏 Agradecimientos

- Flask community por el excelente framework
- Pytest team por las herramientas de testing
- Bootstrap team por el framework CSS
- Docker team por la containerización
- GitLab por el excelente CI/CD

---

<div align="center">

**⭐ Si este proyecto te fue útil, por favor dale una estrella ⭐**

[🚀 Demo en Vivo](https://calculadora-demo.ejemplo.com) | [📊 Documentación API](https://calculadora-api-docs.ejemplo.com) | [🐳 Docker Hub](https://hub.docker.com/r/user/calculadora-web)

</div>
