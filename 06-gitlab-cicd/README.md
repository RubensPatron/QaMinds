# 🔄 Módulo 6: GitLab CI/CD ✅ COMPLETADO

> **Estado**: ✅ **MÓDULO COMPLETADO** - Pipelines completos con quality gates implementados.
> **Progreso del Curso**: 6/8 módulos principales | 🎯 DevOps y automatización avanzada

## 📖 Objetivos

Al completar este módulo, podrás:

- ✅ Configurar pipelines de CI/CD en GitLab
- ✅ Automatizar tests, builds y despliegues
- ✅ Implementar estrategias de deployment multi-ambiente
- ✅ Integrar Docker en pipelines
- ✅ Implementar code quality y security checks
- ✅ Configurar notificaciones y monitoreo
- ✅ Integrar herramientas de linting y formateo
- ✅ Ejecutar BDD testing en pipelines
- ✅ Troubleshooting y optimización de pipelines

## 📋 Configuración Inicial

✅ **Si ejecutaste `python scripts/setup_inicial.py`, las herramientas de CI/CD están instaladas!**

**Para verificar tu entorno:**

```bash
# 🆕 Verificar ambiente virtual automáticamente
python init_module.py

# Verificar herramientas específicas de CI/CD
docker --version
git --version
```

### Conceptos de CI/CD

Este módulo cubre los siguientes temas:

- Conceptos fundamentales de CI/CD y GitLab
- Configuración de pipelines con .gitlab-ci.yml
- Integración con Docker y containerización
- Múltiples ambientes y deployment strategies
- Security scanning y quality gates
- Monitoring, notifications y troubleshooting
- Best practices y optimización de performance

## Ejercicios

El módulo incluye 8 ejercicios prácticos progresivos:

1. **Pipeline Básico con Python** - Configuración inicial
2. **Pipeline con Docker Integration** - Containerización
3. **Multi-Environment Setup** - Múltiples ambientes
4. **Security & Quality Gates** - Análisis de seguridad
5. **Monitoring y Notifications** - Monitoreo y alertas
6. **Advanced Deployment Strategies** - Blue-Green, Canary
7. **Troubleshooting y Optimization** - Solución de problemas
8. **Integración con herramientas externas** - Jira, K8s, Cloud

## Ejemplos

Se incluyen ejemplos completos de configuración:

- `pipeline-basico.yml` - Pipeline básico para Python
- `docker-pipeline.yml` - Pipeline con Docker integration
- `multi-environment.yml` - Configuración multi-ambiente
- `security-pipeline.yml` - Pipeline con security scanning

## ❓ ¿Qué es GitLab CI/CD

**GitLab CI/CD** es una plataforma integrada que automatiza el proceso de desarrollo de software desde el código hasta la producción.

### 🔄 Continuous Integration (CI)

- **Automatización de builds**: Compilación automática del código
- **Ejecución de tests**: Tests unitarios, integración y E2E
- **Validación de calidad**: Linting, formateo y análisis estático
- **Detección temprana**: Identificación rápida de problemas
- **Pre-commit integration**: Validación antes de commits

### 🚀 Continuous Deployment (CD)

- **Despliegues automáticos**: Deploy a staging y producción
- **Estrategias avanzadas**: Blue-Green, Canary, Rolling updates
- **Rollbacks automáticos**: Reversión en caso de errores
- **Gestión de ambientes**: Dev, staging, producción
- **Monitoreo continuo**: Métricas y alertas

## 🏗️ Arquitectura de GitLab CI/CD

### Componentes Principales

```text
📋 Pipeline → 📊 Stages → ⚙️ Jobs → 🤖 Runners
     ↓             ↓          ↓          ↓
  Workflow    Fases del   Tareas    Ejecutores
             pipeline   específicas
```

- **🔄 Pipeline**: Flujo completo de CI/CD definido en `.gitlab-ci.yml`
- **📊 Stages**: Fases del pipeline (quality, test, build, deploy)
- **⚙️ Jobs**: Tareas individuales ejecutadas en paralelo o secuencia
- **🤖 Runners**: Agentes que ejecutan los jobs (shared, specific, docker)
- **📦 Artifacts**: Archivos generados y compartidos entre jobs
- **💾 Cache**: Optimización para dependencias y builds

## 🔧 Configuración con .gitlab-ci.yml

### Pipeline Completo

```yaml
# .gitlab-ci.yml completo
stages:
  - quality
  - test
  - build
  - security
  - deploy
  - monitor

# Variables globales
variables:
  PIP_CACHE_DIR: "$CI_PROJECT_DIR/.cache/pip"
  DOCKER_DRIVER: overlay2
  DOCKER_TLS_CERTDIR: "/certs"

# Cache para optimizar builds
cache:
  paths:
    - .cache/pip
    - node_modules/
    - .pytest_cache/

# Stage: Quality (Linting y formateo)
black_formatting:
  stage: quality
  image: python:3.12
  before_script:
    - pip install black isort flake8
  script:
    - black --check .
    - isort --check-only .
    - flake8 .
  allow_failure: false

# Stage: Testing
unit_tests:
  stage: test
  image: python:3.12
  before_script:
    - pip install -r requirements.txt
    - pip install pytest pytest-cov
  script:
    - pytest --cov=src --cov-report=xml --cov-report=term
  coverage: '/TOTAL.+?(\d+\%)$/'
  artifacts:
    reports:
      coverage_report:
        coverage_format: cobertura
        path: coverage.xml
    paths:
      - coverage.xml
    expire_in: 1 week

# BDD Testing con Behave
bdd_tests:
  stage: test
  image: python:3.12  
  before_script:
    - pip install -r requirements.txt
    - pip install behave
  script:
    - behave features/ --format=json --outfile=bdd_results.json
  artifacts:
    paths:
      - bdd_results.json
    expire_in: 1 week

# Stage: Build
build_docker:
  stage: build
  image: docker:latest
  services:
    - docker:dind
  script:
    - docker build -t $CI_REGISTRY_IMAGE:$CI_COMMIT_SHA .
    - docker push $CI_REGISTRY_IMAGE:$CI_COMMIT_SHA
  only:
    - main
    - develop

# Stage: Security Scanning
security_scan:
  stage: security
  image: python:3.12
  before_script:
    - pip install bandit pip-audit
  script:
    - bandit -r src/ -f json -o bandit-report.json
    - pip-audit --format=json --output=pip-audit-report.json
  artifacts:
    paths:
      - bandit-report.json
      - pip-audit-report.json
    expire_in: 1 week
  allow_failure: true

# Stage: Deploy to Staging
deploy_staging:
  stage: deploy
  image: alpine:latest
  before_script:
    - apk add --no-cache curl
  script:
    - echo "Deploying to staging environment..."
    - curl -X POST "$STAGING_WEBHOOK_URL" -d "version=$CI_COMMIT_SHA"
  environment:
    name: staging
    url: https://staging.ejemplo.com
  only:
    - develop
  when: manual

# Stage: Deploy to Production
deploy_production:
  stage: deploy
  image: alpine:latest
  before_script:
    - apk add --no-cache curl
  script:
    - echo "Deploying to production environment..."
    - curl -X POST "$PRODUCTION_WEBHOOK_URL" -d "version=$CI_COMMIT_SHA"
  environment:
    name: production
    url: https://ejemplo.com
  only:
    - main
  when: manual

# Stage: Monitoring
health_check:
  stage: monitor
  image: alpine:latest
  before_script:
    - apk add --no-cache curl
  script:
    - curl -f "$PRODUCTION_URL/health" || exit 1
  only:
    - main
  when: delayed
  start_in: 5 minutes
```

## 🐳 Integración con Docker

### Dockerfile Optimizado

```dockerfile
# Dockerfile multi-stage para optimización
FROM python:3.12-slim as builder

WORKDIR /app

# Instalar dependencias del sistema
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copiar requirements y instalar dependencias Python
COPY requirements.txt .
RUN pip install --user -r requirements.txt

# Stage de producción
FROM python:3.12-slim

WORKDIR /app

# Copiar dependencias instaladas
COPY --from=builder /root/.local /root/.local

# Copiar código de aplicación
COPY . .

# Crear usuario no-root
RUN useradd --create-home --shell /bin/bash app
USER app

# Variables de entorno
ENV PATH=/root/.local/bin:$PATH
ENV PYTHONPATH=/app

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
  CMD curl -f http://localhost:8000/health || exit 1

# Exponer puerto
EXPOSE 8000

# Comando por defecto
CMD ["python", "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Docker Compose para Desarrollo

```yaml
# docker-compose.yml
version: '3.8'

services:
  app:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://user:pass@db:5432/myapp
      - REDIS_URL=redis://redis:6379
    volumes:
      - .:/app
    depends_on:
      - db
      - redis
    command: uvicorn main:app --host 0.0.0.0 --port 8000 --reload

  db:
    image: postgres:13
    environment:
      POSTGRES_DB: myapp
      POSTGRES_USER: user
      POSTGRES_PASSWORD: pass
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"

  redis:
    image: redis:6-alpine
    ports:
      - "6379:6379"

volumes:
  postgres_data:
```

## 🌍 Estrategias de Deployment

### Blue-Green Deployment

```yaml
# Blue-Green deployment strategy
deploy_blue:
  stage: deploy
  script:
    - kubectl apply -f k8s/blue-deployment.yaml
    - kubectl rollout status deployment/app-blue
    - kubectl patch service/app-service -p '{"spec":{"selector":{"version":"blue"}}}'
  environment:
    name: production-blue
  when: manual

deploy_green:
  stage: deploy  
  script:
    - kubectl apply -f k8s/green-deployment.yaml
    - kubectl rollout status deployment/app-green
    - kubectl patch service/app-service -p '{"spec":{"selector":{"version":"green"}}}'
  environment:
    name: production-green
  when: manual
```

### Canary Deployment

```yaml
# Canary deployment (5% traffic)
deploy_canary:
  stage: deploy
  script:
    - kubectl apply -f k8s/canary-deployment.yaml
    - kubectl patch virtualservice/app-vs --type='json' -p='[{"op": "replace", "path": "/spec/http/0/match/0/headers", "value": {"canary": {"exact": "true"}}}]'
  environment:
    name: production-canary
  when: manual

# Promote canary to full deployment
deploy_promote:
  stage: deploy
  script:
    - kubectl scale deployment app-canary --replicas=10
    - kubectl scale deployment app-main --replicas=0
    - kubectl patch virtualservice/app-vs --type='json' -p='[{"op": "remove", "path": "/spec/http/0/match"}]'
  environment:
    name: production
  when: manual
  dependencies:
    - deploy_canary
```

## 🛡️ Security y Quality Gates

### SonarQube Integration

```yaml
sonarqube_scan:
  stage: quality
  image: sonarsource/sonar-scanner-cli:latest
  script:
    - sonar-scanner
      -Dsonar.projectKey=$CI_PROJECT_NAME
      -Dsonar.sources=.
      -Dsonar.host.url=$SONAR_HOST_URL
      -Dsonar.login=$SONAR_TOKEN
      -Dsonar.python.coverage.reportPaths=coverage.xml
  only:
    - main
    - develop
```

### SAST (Static Application Security Testing)

```yaml
include:
  - template: Security/SAST.gitlab-ci.yml
  - template: Security/Secret-Detection.gitlab-ci.yml
  - template: Security/Dependency-Scanning.gitlab-ci.yml
  - template: Security/Container-Scanning.gitlab-ci.yml

# Custom security job
owasp_zap:
  stage: security
  image: owasp/zap2docker-stable
  script:
    - zap-baseline.py -t $APPLICATION_URL -r zap-report.html
  artifacts:
    paths:
      - zap-report.html
    expire_in: 1 week
  allow_failure: true
```

## 📊 Monitoreo y Notificaciones

### Slack Notifications

```yaml
.notify_slack: &notify_slack
  after_script:
    - |
      if [ "$CI_JOB_STATUS" == "success" ]; then
        curl -X POST -H 'Content-type: application/json' \
          --data '{"text":"✅ Pipeline succeeded for '"$CI_PROJECT_NAME"' ('"$CI_COMMIT_REF_NAME"')"}' \
          $SLACK_WEBHOOK_URL
      else
        curl -X POST -H 'Content-type: application/json' \
          --data '{"text":"❌ Pipeline failed for '"$CI_PROJECT_NAME"' ('"$CI_COMMIT_REF_NAME"')"}' \
          $SLACK_WEBHOOK_URL
      fi

deploy_production:
  <<: *notify_slack
  stage: deploy
  # ... resto del job
```

### Prometheus Metrics

```yaml
# prometheus.yml
global:
  scrape_interval: 15s

scrape_configs:
  - job_name: 'gitlab-ci'
    static_configs:
      - targets: ['localhost:9090']
    metrics_path: /metrics

  - job_name: 'application'
    static_configs:
      - targets: ['app:8000']
    metrics_path: /metrics
```

## 🔧 Variables de Entorno y Secretos

### Configuración de Variables

```yaml
variables:
  # Variables globales
  DATABASE_URL: "postgresql://user:pass@db:5432/myapp"
  LOG_LEVEL: "INFO"

  # Variables por ambiente  
  STAGING_URL: "https://staging.ejemplo.com"
  PRODUCTION_URL: "https://ejemplo.com"

  # Variables protegidas (configurar en GitLab UI)
  # $DATABASE_PASSWORD
  # $API_SECRET_KEY
  # $SLACK_WEBHOOK_URL
```

### Uso en Jobs

```yaml
deploy_staging:
  variables:
    ENVIRONMENT: "staging"
    DATABASE_URL: "$STAGING_DATABASE_URL"
  script:
    - echo "Deploying to $ENVIRONMENT"
    - export SECRET_KEY="$STAGING_SECRET_KEY"
    - ./deploy.sh
```

## 🚨 Troubleshooting Común

### Problemas Frecuentes

| Problema | Causa | Solución |
|----------|-------|----------|
| Pipeline timeout | Jobs muy lentos | Optimizar cache, paralelización |
| Docker build fails | Dependencias faltantes | Verificar Dockerfile, base image |
| Tests intermitentes | Race conditions | Aumentar timeouts, mocks |
| Deploy fallido | Variables incorrectas | Verificar configuración entorno |
| Cache corruption | Versiones conflictivas | Limpiar cache, rebuild |

### Debug de Pipelines

```yaml
debug_job:
  stage: test
  script:
    - echo "=== DEBUG INFORMATION ==="
    - echo "CI_COMMIT_SHA: $CI_COMMIT_SHA"
    - echo "CI_COMMIT_REF_NAME: $CI_COMMIT_REF_NAME"
    - echo "CI_PIPELINE_SOURCE: $CI_PIPELINE_SOURCE"
    - echo "CI_JOB_NAME: $CI_JOB_NAME"
    - ls -la
    - df -h
    - free -m
  when: manual
  allow_failure: true
```

## 🎯 Buenas Prácticas

### ✅ DO

- **Usa cache inteligentemente** para optimizar builds
- **Paraleliza jobs** independientes
- **Implementa health checks** en todos los servicios
- **Usa artifacts** para compartir datos entre jobs
- **Configura rollbacks automáticos**
- **Monitorea métricas** de pipeline y aplicación
- **Usa variables de entorno** para configuración
- **Implementa quality gates** obligatorios

### ❌ DON'T

- No hardcodees **credenciales** en .gitlab-ci.yml
- No hagas **builds monolíticos** muy lentos
- No ignores **tests fallidos**
- No deploys directos a **producción sin validación**
- No uses **shells scripts complejos** inline
- No olvides **limpiar recursos** temporales

## 🎯 Ejercicios Prácticos

1. **Pipeline Básico**: Configurar CI/CD desde cero
2. **Docker Integration**: Builds y deploys con contenedores
3. **Multi-Environment**: Configurar staging y producción
4. **Security Gates**: Implementar análisis de seguridad
5. **Monitoring**: Configurar alertas y métricas
6. **Advanced Deployment**: Blue-Green y Canary
7. **Troubleshooting**: Resolver problemas comunes

## ⏱️ Tiempo Estimado: 2-3 semanas

---

**Archivo siguiente**: `../07-appium-mobile-testing/README.md`

## 💡 Soluciones de referencia

Cuando hayas intentado resolver los ejercicios por tu cuenta (¡o te hayas
implementación de referencia con notas de diseño, errores comunes y
enlaces para profundizar.

> ⚠️ Evita leerlas antes de intentar. El aprendizaje real está en el proceso
> de equivocarse, no en copiar la respuesta correcta.
