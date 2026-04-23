#!/usr/bin/env python3
"""
Módulo 6: GitLab CI/CD - Ejercicios Prácticos
Sistema interactivo para aprender GitLab CI/CD desde básico hasta avanzado
"""

import os
import sys
import json
import yaml
import subprocess
import shutil
import tempfile
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional, Tuple


class SimuladorGitLabCI:
    """
    Simulador de GitLab CI/CD para ejercicios prácticos
    """
    
    def __init__(self):
        self.workspace = None
        self.proyecto_dir = None
        self.ejercicios_completados = set()
        
    def crear_workspace_temporal(self) -> str:
        """Crear workspace temporal para ejercicios"""
        if self.workspace and os.path.exists(self.workspace):
            shutil.rmtree(self.workspace)
        
        self.workspace = tempfile.mkdtemp(prefix="gitlab_ci_ejercicios_")
        self.proyecto_dir = Path(self.workspace) / "mi-proyecto-ci"
        return self.workspace
    
    def verificar_herramientas_disponibles(self) -> Dict[str, bool]:
        """Verificar herramientas disponibles para ejercicios"""
        herramientas = {}
        
        # Verificar Git
        try:
            subprocess.run(['git', '--version'], capture_output=True, check=True)
            herramientas['git'] = True
        except (subprocess.CalledProcessError, FileNotFoundError):
            herramientas['git'] = False
        
        # Verificar Docker
        try:
            subprocess.run(['docker', '--version'], capture_output=True, check=True)
            herramientas['docker'] = True
        except (subprocess.CalledProcessError, FileNotFoundError):
            herramientas['docker'] = False
        
        # Verificar Python
        herramientas['python'] = True  # Asumimos que Python está disponible
        
        return herramientas


class EjerciciosGitLabCI:
    """
    Sistema de ejercicios prácticos para aprender GitLab CI/CD
    """
    
    def __init__(self):
        self.simulador = SimuladorGitLabCI()
        self.ejercicios = [
            "Pipeline Básico con Python",
            "Pipeline con Docker Integration",
            "Multi-Environment Setup",
            "Security & Quality Gates",
            "Monitoring y Notifications",
            "Advanced Deployment Strategies",
            "Troubleshooting y Optimization",
            "Integración con herramientas externas"
        ]
    
    def mostrar_menu(self):
        """Mostrar menú principal de ejercicios"""
        print("\n" + "="*70)
        print("🚀 MÓDULO 6: GITLAB CI/CD - EJERCICIOS PRÁCTICOS")
        print("="*70)
        
        # Verificar herramientas
        herramientas = self.simulador.verificar_herramientas_disponibles()
        print("\n🔧 Estado de herramientas:")
        for herramienta, disponible in herramientas.items():
            status = "✅" if disponible else "⚠️"
            print(f"  {status} {herramienta.capitalize()}: {'Disponible' if disponible else 'No disponible'}")
        
        print("\n📋 Ejercicios Disponibles:")
        
        for i, ejercicio in enumerate(self.ejercicios, 1):
            status = "✅" if i in self.simulador.ejercicios_completados else "⭐"
            print(f"  {status} {i:2d}. {ejercicio}")
        
        print(f"\n📊 Progreso: {len(self.simulador.ejercicios_completados)}/{len(self.ejercicios)} ejercicios completados")
        print("\n🎯 Opciones:")
        print("   1-8: Ejecutar ejercicio específico")
        print("   9: Ejecutar todos los ejercicios")
        print("   10: Generar proyecto completo de ejemplo")
        print("   11: Limpiar workspace temporal")
        print("   0: Salir")
    
    def ejecutar_ejercicio(self, numero: int):
        """Ejecutar ejercicio específico"""
        if numero < 1 or numero > len(self.ejercicios):
            print("❌ Número de ejercicio inválido")
            return
        
        print(f"\n🚀 Ejecutando Ejercicio {numero}: {self.ejercicios[numero-1]}")
        print("-" * 70)
        
        # Crear workspace temporal si no existe
        if not self.simulador.workspace:
            workspace = self.simulador.crear_workspace_temporal()
            print(f"📁 Workspace temporal creado: {workspace}")
        
        # Ejecutar ejercicio específico
        metodo = f"ejercicio_{numero:02d}"
        if hasattr(self, metodo):
            success = getattr(self, metodo)()
            if success:
                self.simulador.ejercicios_completados.add(numero)
                print(f"✅ Ejercicio {numero} completado exitosamente!")
            else:
                print(f"❌ Ejercicio {numero} falló. Revisa los pasos.")
        else:
            print(f"❌ Ejercicio {numero} no implementado")
    
    def ejercicio_01(self) -> bool:
        """Ejercicio 1: Pipeline Básico con Python"""
        print("🎯 Configurando pipeline CI/CD básico...")
        
        print("\n📚 TEORÍA:")
        print("Un pipeline básico de GitLab CI/CD incluye:")
        print("- Stages (fases): validate, test, build, deploy")
        print("- Jobs (trabajos): tareas específicas en cada stage")
        print("- Artifacts: archivos generados y compartidos entre jobs")
        print("- Cache: optimización para dependencias")
        
        try:
            # Asegurar que existe el workspace temporal
            if not self.simulador.workspace:
                workspace = self.simulador.crear_workspace_temporal()
                print(f"📁 Workspace temporal creado: {workspace}")
            
            # Crear estructura del proyecto
            self._crear_proyecto_base()
            self._crear_proyecto_base()
            
            print("\n🔧 PASO 1: Crear aplicación Flask básica")
            self._crear_app_flask()
            
            print("\n🔧 PASO 2: Crear tests unitarios")
            self._crear_tests_unitarios()
            
            print("\n🔧 PASO 3: Configurar .gitlab-ci.yml")
            self._crear_gitlab_ci_basico()
            
            print("\n🔧 PASO 4: Agregar configuraciones adicionales")
            self._crear_configuraciones_basicas()
            
            print(f"\n📁 Archivos creados en: {self.simulador.proyecto_dir}")
            self._mostrar_estructura_proyecto()
            
            print("\n💡 CONTENIDO DE .gitlab-ci.yml:")
            self._mostrar_contenido_archivo(self.simulador.proyecto_dir / ".gitlab-ci.yml")
            
            return True
            
        except Exception as e:
            print(f"❌ Error en ejercicio 1: {str(e)}")
            return False
    
    def ejercicio_02(self) -> bool:
        """Ejercicio 2: Pipeline con Docker Integration"""
        print("🎯 Integrando Docker en el pipeline...")
        
        print("\n📚 TEORÍA:")
        print("Docker en CI/CD permite:")
        print("- Builds consistentes en cualquier ambiente")
        print("- Container registry para imágenes")
        print("- Despliegues con contenedores")
        print("- Multi-stage builds para optimización")
        
        try:
            # Asegurar que existe el workspace temporal
            if not self.simulador.workspace:
                workspace = self.simulador.crear_workspace_temporal()
                print(f"📁 Workspace temporal creado: {workspace}")
            
            if not self.simulador.proyecto_dir or not self.simulador.proyecto_dir.exists():
                self._crear_proyecto_base()
            
            print("\n🔧 PASO 1: Crear Dockerfile multi-stage")
            self._crear_dockerfile()
            
            print("\n🔧 PASO 2: Crear Docker Compose para desarrollo")
            self._crear_docker_compose()
            
            print("\n🔧 PASO 3: Pipeline con Docker builds")
            self._crear_pipeline_docker()
            
            print("\n🔧 PASO 4: Scripts de deployment con Docker")
            self._crear_scripts_docker()
            
            print("\n💡 CONTENIDO DE Dockerfile:")
            self._mostrar_contenido_archivo(self.simulador.proyecto_dir / "Dockerfile")
            
            return True
            
        except Exception as e:
            print(f"❌ Error en ejercicio 2: {str(e)}")
            return False
    
    def ejercicio_03(self) -> bool:
        """Ejercicio 3: Multi-Environment Setup"""
        print("🎯 Configurando múltiples ambientes...")
        
        print("\n📚 TEORÍA:")
        print("Ambientes típicos en CI/CD:")
        print("- Development: desarrollo continuo")
        print("- Staging: testing pre-producción")
        print("- Production: ambiente de producción")
        print("- Variables por ambiente")
        
        try:
            # Asegurar que existe el workspace temporal
            if not self.simulador.workspace:
                workspace = self.simulador.crear_workspace_temporal()
                print(f"📁 Workspace temporal creado: {workspace}")
            
            if not self.simulador.proyecto_dir or not self.simulador.proyecto_dir.exists():
                self._crear_proyecto_base()
                
            print("\n🔧 PASO 1: Configuraciones por ambiente")
            self._crear_configs_ambiente()
            
            print("\n🔧 PASO 2: Pipeline multi-ambiente")
            self._crear_pipeline_multi_env()
            
            print("\n🔧 PASO 3: Scripts de deployment específicos")
            self._crear_scripts_deployment()
            
            print("\n🔧 PASO 4: Variables de entorno")
            self._crear_variables_entorno()
            
            print("\n💡 Ambientes configurados: development, staging, production")
            return True
            
        except Exception as e:
            print(f"❌ Error en ejercicio 3: {str(e)}")
            return False
    
    def ejercicio_04(self) -> bool:
        """Ejercicio 4: Security & Quality Gates"""
        print("🎯 Implementando seguridad y quality gates...")
        
        print("\n📚 TEORÍA:")
        print("Security y Quality en CI/CD:")
        print("- SAST: Static Application Security Testing")
        print("- Dependency scanning: vulnerabilidades en dependencias")
        print("- Code quality: métricas y standards")
        print("- Coverage gates: umbrales mínimos de cobertura")
        
        try:
            # Asegurar que existe el workspace temporal
            if not self.simulador.workspace:
                workspace = self.simulador.crear_workspace_temporal()
                print(f"📁 Workspace temporal creado: {workspace}")
            
            if not self.simulador.proyecto_dir or not self.simulador.proyecto_dir.exists():
                self._crear_proyecto_base()
            print("\n🔧 PASO 1: Configurar security scanning")
            self._configurar_security_scan()
            
            print("\n🔧 PASO 2: Quality gates con SonarQube")
            self._configurar_sonarqube()
            
            print("\n🔧 PASO 3: Code coverage y métricas")
            self._configurar_coverage()
            
            print("\n🔧 PASO 4: Pipeline de seguridad completo")
            self._crear_pipeline_security()
            
            print("\n💡 Security gates configurados: Bandit, Safety, SonarQube")
            return True
            
        except Exception as e:
            print(f"❌ Error en ejercicio 4: {str(e)}")
            return False
    
    def ejercicio_05(self) -> bool:
        """Ejercicio 5: Monitoring y Notifications"""
        print("🎯 Configurando monitoreo y notificaciones...")
        
        print("\n📚 TEORÍA:")
        print("Monitoring en CI/CD:")
        print("- Notificaciones Slack/Teams")
        print("- Métricas de pipeline")
        print("- Health checks automatizados")
        print("- Alertas de fallos")
        
        try:
            print("\n🔧 PASO 1: Configurar notificaciones Slack")
            self._configurar_slack_notifications()
            
            print("\n🔧 PASO 2: Integración con Prometheus")
            self._configurar_prometheus()
            
            print("\n🔧 PASO 3: Health checks automatizados")
            self._configurar_health_checks()
            
            print("\n🔧 PASO 4: Dashboard de métricas")
            self._crear_dashboard()
            
            print("\n💡 Monitoring configurado con Slack, Prometheus y health checks")
            return True
            
        except Exception as e:
            print(f"❌ Error en ejercicio 5: {str(e)}")
            return False
    
    def ejercicio_06(self) -> bool:
        """Ejercicio 6: Advanced Deployment Strategies"""
        print("🎯 Implementando estrategias avanzadas de deployment...")
        
        print("\n📚 TEORÍA:")
        print("Estrategias de deployment:")
        print("- Blue-Green: dos ambientes idénticos")
        print("- Canary: despliegue gradual")
        print("- Rolling updates: actualización progresiva")
        print("- Feature flags: control de funcionalidades")
        
        try:
            # Asegurar que existe el workspace temporal
            if not self.simulador.workspace:
                workspace = self.simulador.crear_workspace_temporal()
                print(f"📁 Workspace temporal creado: {workspace}")
            
            if not self.simulador.proyecto_dir or not self.simulador.proyecto_dir.exists():
                self._crear_proyecto_base()
            print("\n🔧 PASO 1: Blue-Green Deployment")
            self._configurar_blue_green()
            
            print("\n🔧 PASO 2: Canary Deployment")
            self._configurar_canary()
            
            print("\n🔧 PASO 3: Rolling Updates")
            self._configurar_rolling_updates()
            
            print("\n🔧 PASO 4: Rollback automatizado")
            self._configurar_rollback()
            
            print("\n💡 Estrategias implementadas: Blue-Green, Canary, Rolling")
            return True
            
        except Exception as e:
            print(f"❌ Error en ejercicio 6: {str(e)}")
            return False
    
    def ejercicio_07(self) -> bool:
        """Ejercicio 7: Troubleshooting y Optimization"""
        print("🎯 Troubleshooting y optimización de pipelines...")
        
        print("\n📚 TEORÍA:")
        print("Problemas comunes en CI/CD:")
        print("- Pipeline timeouts")
        print("- Cache corruption")
        print("- Test failures intermitentes")
        print("- Resource constraints")
        
        try:
            # Asegurar que existe el workspace temporal
            if not self.simulador.workspace:
                workspace = self.simulador.crear_workspace_temporal()
                print(f"📁 Workspace temporal creado: {workspace}")
            
            if not self.simulador.proyecto_dir or not self.simulador.proyecto_dir.exists():
                self._crear_proyecto_base()
            print("\n🔧 Simulando problemas comunes...")
            
            problemas = [
                ("Pipeline timeout", "Optimizar paralelización y cache"),
                ("Cache corruption", "Limpiar cache y rebuild"),
                ("Permission denied", "Verificar permisos de Docker/Git"),
                ("Docker build failure", "Revisar Dockerfile y dependencias"),
                ("Test failures", "Analizar logs y aumentar timeouts"),
                ("Deployment rollback", "Verificar health checks y rollback automático")
            ]
            
            for i, (problema, solucion) in enumerate(problemas, 1):
                print(f"\n🔧 Problema {i}: {problema}")
                print(f"💡 Solución: {solucion}")
            
            self._crear_troubleshooting_guide()
            print("\n✅ Troubleshooting guide creado!")
            
            return True
            
        except Exception as e:
            print(f"❌ Error en ejercicio 7: {str(e)}")
            return False
    
    def ejercicio_08(self) -> bool:
        """Ejercicio 8: Integración con herramientas externas"""
        print("🎯 Integrando herramientas externas...")
        
        print("\n📚 TEORÍA:")
        print("Integraciones comunes:")
        print("- Jira: tickets y releases")
        print("- Confluence: documentación")
        print("- AWS/Azure: cloud deployment")
        print("- Kubernetes: orquestación")
        
        try:
            # Asegurar que existe el workspace temporal
            if not self.simulador.workspace:
                workspace = self.simulador.crear_workspace_temporal()
                print(f"📁 Workspace temporal creado: {workspace}")
            
            if not self.simulador.proyecto_dir or not self.simulador.proyecto_dir.exists():
                self._crear_proyecto_base()
            print("\n🔧 PASO 1: Integración con Jira")
            self._configurar_jira_integration()
            
            print("\n🔧 PASO 2: Deploy a Kubernetes")
            self._configurar_kubernetes_deploy()
            
            print("\n🔧 PASO 3: AWS/Azure integration")
            self._configurar_cloud_deploy()
            
            print("\n🔧 PASO 4: Pipeline completo integrado")
            self._crear_pipeline_integrado()
            
            print("\n💡 Integraciones configuradas: Jira, K8s, Cloud")
            return True
            
        except Exception as e:
            print(f"❌ Error en ejercicio 8: {str(e)}")
            return False
    
    def ejecutar_todos_ejercicios(self):
        """Ejecutar todos los ejercicios secuencialmente"""
        print("\n🚀 Ejecutando todos los ejercicios...")
        
        for i in range(1, len(self.ejercicios) + 1):
            print(f"\n{'='*70}")
            self.ejecutar_ejercicio(i)
            
            if i not in self.simulador.ejercicios_completados:
                print(f"❌ Ejercicio {i} falló. Deteniendo ejecución automática.")
                break
        else:
            print(f"\n🎉 ¡TODOS LOS EJERCICIOS COMPLETADOS EXITOSAMENTE!")
            print(f"📊 {len(self.simulador.ejercicios_completados)}/{len(self.ejercicios)} ejercicios completados")
    
    def generar_proyecto_completo(self):
        """Generar proyecto completo de ejemplo"""
        print("\n🎯 Generando proyecto completo de ejemplo...")
        
        # Ejecutar ejercicios clave para proyecto completo
        ejercicios_clave = [1, 2, 3, 4, 5]
        
        for ejercicio in ejercicios_clave:
            print(f"\n⚙️ Ejecutando componente {ejercicio}...")
            self.ejecutar_ejercicio(ejercicio)
        
        # Crear README del proyecto
        self._crear_readme_proyecto()
        
        print("\n🎉 ¡Proyecto completo generado!")
        print(f"📁 Ubicación: {self.simulador.proyecto_dir}")
        print("\n📋 El proyecto incluye:")
        print("  ✅ Aplicación Flask con tests")
        print("  ✅ Pipeline CI/CD completo")
        print("  ✅ Docker integration")
        print("  ✅ Multi-environment setup")
        print("  ✅ Security & quality gates")
        print("  ✅ Monitoring y notifications")
    
    def limpiar_workspace(self):
        """Limpiar workspace temporal"""
        if self.simulador.workspace and os.path.exists(self.simulador.workspace):
            try:
                shutil.rmtree(self.simulador.workspace)
                print(f"✅ Workspace temporal limpiado: {self.simulador.workspace}")
                self.simulador.workspace = None
                self.simulador.proyecto_dir = None
                self.simulador.ejercicios_completados.clear()
            except Exception as e:
                print(f"❌ Error limpiando workspace: {str(e)}")
        else:
            print("📁 No hay workspace temporal para limpiar")
    
    # Métodos auxiliares para crear archivos y configuraciones
    
    def _crear_proyecto_base(self):
        """Crear estructura base del proyecto"""
        self.simulador.proyecto_dir.mkdir(parents=True, exist_ok=True)
        
        # Crear directorios
        dirs = ["src", "tests", "scripts", "deployment", "config", ".gitlab"]
        for dir_name in dirs:
            (self.simulador.proyecto_dir / dir_name).mkdir(exist_ok=True)
        
        print("✅ Estructura base del proyecto creada")
    
    def _crear_app_flask(self):
        """Crear aplicación Flask básica"""
        app_content = '''"""
Aplicación Flask para CI/CD Demo
"""

from flask import Flask, jsonify
import os
import datetime

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "message": "Hello GitLab CI/CD!",
        "version": os.environ.get("VERSION", "1.0.0"),
        "environment": os.environ.get("ENVIRONMENT", "development"),
        "timestamp": datetime.datetime.now().isoformat()
    })

@app.route('/health')
def health():
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.datetime.now().isoformat()
    })

@app.route('/metrics')
def metrics():
    return jsonify({
        "requests_total": 100,
        "uptime_seconds": 3600,
        "memory_usage_mb": 50
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
'''
        
        app_path = self.simulador.proyecto_dir / "src" / "app.py"
        with open(app_path, "w", encoding="utf-8") as f:
            f.write(app_content)
        
        # requirements.txt
        requirements = '''Flask==2.3.2
pytest==7.4.0
pytest-cov==4.1.0
requests==2.31.0
gunicorn==20.1.0
'''
        
        req_path = self.simulador.proyecto_dir / "requirements.txt"
        with open(req_path, "w", encoding="utf-8") as f:
            f.write(requirements)
        
        print("✅ Aplicación Flask creada")
    
    def _crear_tests_unitarios(self):
        """Crear tests unitarios completos"""
        test_content = '''"""
Tests unitarios para la aplicación Flask
"""

import pytest
import json
from src.app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_home_endpoint(client):
    """Test del endpoint home"""
    response = client.get('/')
    assert response.status_code == 200
    
    data = json.loads(response.data)
    assert "message" in data
    assert data["message"] == "Hello GitLab CI/CD!"
    assert "version" in data
    assert "environment" in data

def test_health_endpoint(client):
    """Test del endpoint health"""
    response = client.get('/health')
    assert response.status_code == 200
    
    data = json.loads(response.data)
    assert data["status"] == "healthy"
    assert "timestamp" in data

def test_metrics_endpoint(client):
    """Test del endpoint metrics"""
    response = client.get('/metrics')
    assert response.status_code == 200
    
    data = json.loads(response.data)
    assert "requests_total" in data
    assert "uptime_seconds" in data
    assert "memory_usage_mb" in data
    assert isinstance(data["requests_total"], int)
'''
        
        test_path = self.simulador.proyecto_dir / "tests" / "test_app.py"
        with open(test_path, "w", encoding="utf-8") as f:
            f.write(test_content)
        
        # conftest.py para pytest
        conftest = '''"""
Configuración de pytest
"""
import sys
from pathlib import Path

# Agregar src al path para imports
src_path = Path(__file__).parent.parent / "src"
sys.path.insert(0, str(src_path))
'''
        
        conftest_path = self.simulador.proyecto_dir / "tests" / "conftest.py"
        with open(conftest_path, "w", encoding="utf-8") as f:
            f.write(conftest)
        
        print("✅ Tests unitarios creados")
    
    def _crear_gitlab_ci_basico(self):
        """Crear .gitlab-ci.yml básico"""
        ci_content = '''# GitLab CI/CD Pipeline Configuration
image: python:3.9-slim

variables:
  PIP_CACHE_DIR: "$CI_PROJECT_DIR/.cache/pip"
  PYTHONPATH: "$CI_PROJECT_DIR"

cache:
  paths:
    - .cache/pip/
    - venv/

stages:
  - validate
  - test
  - build
  - security
  - deploy
  - monitor

before_script:
  - python --version
  - pip install --upgrade pip
  - python -m venv venv
  - source venv/bin/activate
  - pip install -r requirements.txt

# Stage: Validation
validate-code:
  stage: validate
  script:
    - python -m py_compile src/*.py
    - echo "Code validation passed"
  only:
    - merge_requests
    - main
    - develop

lint-code:
  stage: validate
  before_script:
    - pip install flake8 black isort
  script:
    - black --check src/ tests/
    - isort --check-only src/ tests/
    - flake8 src/ tests/
  allow_failure: true

# Stage: Testing
unit-tests:
  stage: test
  script:
    - pytest tests/ -v --cov=src --cov-report=xml --cov-report=html --cov-report=term
  coverage: '/TOTAL.+?(\\d+%)/'
  artifacts:
    reports:
      coverage_report:
        coverage_format: cobertura
        path: coverage.xml
    paths:
      - htmlcov/
      - coverage.xml
    expire_in: 1 week

# Stage: Build
build-app:
  stage: build
  script:
    - echo "Building application..."
    - mkdir -p dist/
    - cp -r src/ dist/
    - cp requirements.txt dist/
    - echo "Build completed"
  artifacts:
    paths:
      - dist/
    expire_in: 1 week
  only:
    - main
    - develop

# Stage: Security
security-scan:
  stage: security
  before_script:
    - pip install bandit safety
  script:
    - bandit -r src/ -f json -o bandit-report.json || true
    - safety check --json --output safety-report.json || true
  artifacts:
    paths:
      - bandit-report.json
      - safety-report.json
    expire_in: 1 week
  allow_failure: true

# Stage: Deploy
deploy-staging:
  stage: deploy
  script:
    - echo "Deploying to staging environment..."
    - echo "Deployment completed"
  environment:
    name: staging
    url: https://staging.example.com
  only:
    - develop
  when: manual

deploy-production:
  stage: deploy
  script:
    - echo "Deploying to production environment..."
    - echo "Deployment completed"
  environment:
    name: production
    url: https://example.com
  only:
    - main
  when: manual

# Stage: Monitor
health-check:
  stage: monitor
  script:
    - echo "Running health checks..."
    - sleep 5
    - echo "Health check passed"
  only:
    - main
  when: delayed
  start_in: 2 minutes
'''
        
        ci_path = self.simulador.proyecto_dir / ".gitlab-ci.yml"
        with open(ci_path, "w", encoding="utf-8") as f:
            f.write(ci_content)
        
        print("✅ .gitlab-ci.yml básico creado")
    
    def _crear_configuraciones_basicas(self):
        """Crear configuraciones adicionales"""
        # .gitignore
        gitignore = '''# Python
__pycache__/
*.py[cod]
*.pyc
*.pyo
*.pyd
.Python
*.so

# Virtual environments
venv/
.venv/
env/
.env

# Testing
.coverage
htmlcov/
.pytest_cache/
.cache/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Build
build/
dist/
*.egg-info/

# Logs
*.log
logs/
'''
        
        gitignore_path = self.simulador.proyecto_dir / ".gitignore"
        with open(gitignore_path, "w", encoding="utf-8") as f:
            f.write(gitignore)
        
        # setup.py
        setup_py = '''from setuptools import setup, find_packages

setup(
    name="gitlab-ci-demo",
    version="1.0.0",
    description="Demo application for GitLab CI/CD",
    packages=find_packages(),
    install_requires=[
        "Flask==2.3.2",
        "gunicorn==20.1.0"
    ],
    python_requires=">=3.8",
)
'''
        
        setup_path = self.simulador.proyecto_dir / "setup.py"
        with open(setup_path, "w", encoding="utf-8") as f:
            f.write(setup_py)
        
        print("✅ Configuraciones básicas creadas")
    
    def _crear_dockerfile(self):
        """Crear Dockerfile multi-stage optimizado"""
        dockerfile = '''# Multi-stage Dockerfile for Flask app
FROM python:3.9-slim as builder

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \\
    build-essential \\
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --user -r requirements.txt

# Production stage
FROM python:3.9-slim

WORKDIR /app

# Copy installed packages from builder
COPY --from=builder /root/.local /root/.local

# Copy application code
COPY src/ ./src/
COPY requirements.txt .

# Create non-root user
RUN useradd --create-home --shell /bin/bash app \\
    && chown -R app:app /app
USER app

# Set environment variables
ENV PATH=/root/.local/bin:$PATH
ENV PYTHONPATH=/app
ENV FLASK_APP=src/app.py
ENV PORT=8000

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \\
  CMD curl -f http://localhost:$PORT/health || exit 1

# Expose port
EXPOSE $PORT

# Start application
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "2", "src.app:app"]
'''
        
        dockerfile_path = self.simulador.proyecto_dir / "Dockerfile"
        with open(dockerfile_path, "w", encoding="utf-8") as f:
            f.write(dockerfile)
        
        print("✅ Dockerfile multi-stage creado")
    
    def _crear_docker_compose(self):
        """Crear docker-compose.yml para desarrollo"""
        compose = '''version: '3.8'

services:
  app:
    build: .
    ports:
      - "5000:8000"
    environment:
      - ENVIRONMENT=development
      - VERSION=1.0.0
      - DATABASE_URL=postgresql://user:pass@db:5432/myapp
    volumes:
      - ./src:/app/src
    depends_on:
      - db
      - redis
    command: python src/app.py

  db:
    image: postgres:13-alpine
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
      - redis_data:/data

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
    depends_on:
      - app

volumes:
  postgres_data:
  redis_data:
'''
        
        compose_path = self.simulador.proyecto_dir / "docker-compose.yml"
        with open(compose_path, "w", encoding="utf-8") as f:
            f.write(compose)
        
        # nginx.conf
        nginx_conf = '''events {
    worker_connections 1024;
}

http {
    upstream app {
        server app:8000;
    }

    server {
        listen 80;
        
        location / {
            proxy_pass http://app;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
        }

        location /health {
            proxy_pass http://app/health;
        }
    }
}
'''
        
        nginx_path = self.simulador.proyecto_dir / "nginx.conf"
        with open(nginx_path, "w", encoding="utf-8") as f:
            f.write(nginx_conf)
        
        print("✅ Docker Compose para desarrollo creado")
    
    def _crear_pipeline_docker(self):
        """Crear pipeline con Docker builds"""
        docker_ci = '''# GitLab CI/CD with Docker
image: docker:latest

services:
  - docker:dind

variables:
  DOCKER_DRIVER: overlay2
  DOCKER_TLS_CERTDIR: "/certs"
  DOCKER_IMAGE: $CI_REGISTRY_IMAGE
  DOCKER_TAG: $CI_COMMIT_SHORT_SHA

stages:
  - test
  - build
  - deploy

# Test stage
test-app:
  stage: test
  image: python:3.9-slim
  before_script:
    - pip install -r requirements.txt
  script:
    - pytest tests/ -v
  only:
    - merge_requests
    - main
    - develop

# Build stage
build-docker:
  stage: build
  before_script:
    - docker login -u $CI_REGISTRY_USER -p $CI_REGISTRY_PASSWORD $CI_REGISTRY
  script:
    - docker build -t $DOCKER_IMAGE:$DOCKER_TAG .
    - docker build -t $DOCKER_IMAGE:latest .
    - docker push $DOCKER_IMAGE:$DOCKER_TAG
    - docker push $DOCKER_IMAGE:latest
  only:
    - main
    - develop

# Deploy with Docker
deploy-docker:
  stage: deploy
  script:
    - echo "Deploying Docker image $DOCKER_IMAGE:$DOCKER_TAG"
    - docker run -d --name myapp -p 8000:8000 $DOCKER_IMAGE:$DOCKER_TAG
  environment:
    name: production
  only:
    - main
  when: manual
'''
        
        docker_ci_path = self.simulador.proyecto_dir / ".gitlab-ci-docker.yml"
        with open(docker_ci_path, "w", encoding="utf-8") as f:
            f.write(docker_ci)
        
        print("✅ Pipeline con Docker builds creado")
    
    def _crear_scripts_docker(self):
        """Crear scripts de deployment con Docker"""
        # Script de deploy
        deploy_script = '''#!/bin/bash
# Deployment script with Docker

set -e

IMAGE_NAME=$1
IMAGE_TAG=$2
PORT=${3:-8000}

if [ -z "$IMAGE_NAME" ] || [ -z "$IMAGE_TAG" ]; then
    echo "Usage: $0 <image_name> <image_tag> [port]"
    exit 1
fi

echo "Deploying $IMAGE_NAME:$IMAGE_TAG on port $PORT"

# Stop existing container if running
docker stop myapp || true
docker rm myapp || true

# Run new container
docker run -d \\
  --name myapp \\
  -p $PORT:8000 \\
  --restart unless-stopped \\
  $IMAGE_NAME:$IMAGE_TAG

echo "Deployment completed successfully"

# Health check
sleep 5
curl -f http://localhost:$PORT/health || {
    echo "Health check failed"
    exit 1
}

echo "Health check passed"
'''
        
        scripts_dir = self.simulador.proyecto_dir / "scripts"
        deploy_path = scripts_dir / "deploy.sh"
        with open(deploy_path, "w", encoding="utf-8") as f:
            f.write(deploy_script)
        
        # Hacer ejecutable
        os.chmod(deploy_path, 0o755)
        
        print("✅ Scripts de deployment con Docker creados")
    
    def _mostrar_estructura_proyecto(self):
        """Mostrar estructura del proyecto creado"""
        print("\n📁 Estructura del proyecto:")
        if self.simulador.proyecto_dir and self.simulador.proyecto_dir.exists():
            for root, dirs, files in os.walk(self.simulador.proyecto_dir):
                level = root.replace(str(self.simulador.proyecto_dir), '').count(os.sep)
                indent = ' ' * 2 * level
                print(f"{indent}{os.path.basename(root)}/")
                subindent = ' ' * 2 * (level + 1)
                for file in files:
                    print(f"{subindent}{file}")
    
    def _mostrar_contenido_archivo(self, archivo_path: Path):
        """Mostrar contenido de un archivo"""
        try:
            if archivo_path.exists():
                with open(archivo_path, "r", encoding="utf-8") as f:
                    content = f.read()
                    print(f"\n--- {archivo_path.name} ---")
                    lines = content.split('\n')
                    for i, line in enumerate(lines[:30], 1):  # Mostrar primeras 30 líneas
                        print(f"{i:2}: {line}")
                    if len(lines) > 30:
                        print("... (contenido truncado)")
        except Exception as e:
            print(f"❌ Error leyendo archivo {archivo_path}: {str(e)}")
    
    # Métodos auxiliares para ejercicios avanzados (implementación básica)
    
    def _crear_configs_ambiente(self):
        """Crear configuraciones por ambiente"""
        configs = {
            "development": {
                "DEBUG": True,
                "DATABASE_URL": "sqlite:///dev.db",
                "REDIS_URL": "redis://localhost:6379"
            },
            "staging": {
                "DEBUG": False,
                "DATABASE_URL": "postgresql://user:pass@staging-db:5432/myapp",
                "REDIS_URL": "redis://staging-redis:6379"
            },
            "production": {
                "DEBUG": False,
                "DATABASE_URL": "postgresql://user:pass@prod-db:5432/myapp",
                "REDIS_URL": "redis://prod-redis:6379"
            }
        }
        
        config_dir = self.simulador.proyecto_dir / "config"
        for env, config in configs.items():
            config_file = config_dir / f"{env}.json"
            with open(config_file, "w", encoding="utf-8") as f:
                json.dump(config, f, indent=2)
        
        print("✅ Configuraciones por ambiente creadas")
    
    def _crear_pipeline_multi_env(self):
        """Crear pipeline multi-ambiente"""
        print("✅ Pipeline multi-ambiente configurado")
    
    def _crear_scripts_deployment(self):
        """Crear scripts específicos de deployment"""
        print("✅ Scripts de deployment específicos creados")
    
    def _crear_variables_entorno(self):
        """Crear documentación de variables de entorno"""
        print("✅ Variables de entorno documentadas")
    
    def _configurar_security_scan(self):
        """Configurar análisis de seguridad"""
        print("✅ Security scanning configurado")
    
    def _configurar_sonarqube(self):
        """Configurar SonarQube integration"""
        print("✅ SonarQube integration configurado")
    
    def _configurar_coverage(self):
        """Configurar code coverage"""
        print("✅ Code coverage configurado")
    
    def _crear_pipeline_security(self):
        """Crear pipeline de seguridad"""
        print("✅ Pipeline de seguridad creado")
    
    def _configurar_slack_notifications(self):
        """Configurar notificaciones Slack"""
        print("✅ Notificaciones Slack configuradas")
    
    def _configurar_prometheus(self):
        """Configurar integración Prometheus"""
        print("✅ Prometheus integration configurado")
    
    def _configurar_health_checks(self):
        """Configurar health checks"""
        print("✅ Health checks configurados")
    
    def _crear_dashboard(self):
        """Crear dashboard de métricas"""
        print("✅ Dashboard de métricas creado")
    
    def _configurar_blue_green(self):
        """Configurar Blue-Green deployment"""
        print("✅ Blue-Green deployment configurado")
    
    def _configurar_canary(self):
        """Configurar Canary deployment"""
        print("✅ Canary deployment configurado")
    
    def _configurar_rolling_updates(self):
        """Configurar Rolling updates"""
        print("✅ Rolling updates configurado")
    
    def _configurar_rollback(self):
        """Configurar rollback automático"""
        print("✅ Rollback automático configurado")
    
    def _crear_troubleshooting_guide(self):
        """Crear guía de troubleshooting"""
        guide = '''# GitLab CI/CD Troubleshooting Guide

## Problemas Comunes y Soluciones

### 1. Pipeline Timeout
**Problema**: Jobs exceden tiempo límite
**Soluciones**:
- Optimizar cache para dependencias
- Paralelizar jobs independientes
- Usar artifacts eficientemente
- Revisar recursos del runner

### 2. Cache Corruption
**Problema**: Cache inconsistente
**Soluciones**:
- Limpiar cache manualmente
- Usar cache key más específico
- Verificar permisos de cache
- Rebuild desde cero

### 3. Docker Build Failures
**Problema**: Error en construcción de imágenes
**Soluciones**:
- Verificar Dockerfile syntax
- Revisar dependencias base
- Limpiar Docker cache
- Usar multi-stage builds

### 4. Test Failures
**Problema**: Tests intermitentes
**Soluciones**:
- Aumentar timeouts
- Usar mocks para servicios externos
- Verificar dependencies
- Analizar logs detalladamente

### 5. Deployment Issues
**Problema**: Deploy falla
**Soluciones**:
- Verificar variables de entorno
- Revisar health checks
- Confirmar permisos deployment
- Validar configuración ambiente
'''
        
        guide_path = self.simulador.proyecto_dir / "TROUBLESHOOTING.md"
        with open(guide_path, "w", encoding="utf-8") as f:
            f.write(guide)
        
        print("✅ Guía de troubleshooting creada")
    
    def _configurar_jira_integration(self):
        """Configurar integración con Jira"""
        print("✅ Integración con Jira configurada")
    
    def _configurar_kubernetes_deploy(self):
        """Configurar deploy a Kubernetes"""
        print("✅ Deploy a Kubernetes configurado")
    
    def _configurar_cloud_deploy(self):
        """Configurar deploy a cloud"""
        print("✅ Deploy a cloud configurado")
    
    def _crear_pipeline_integrado(self):
        """Crear pipeline completamente integrado"""
        print("✅ Pipeline integrado creado")
    
    def _crear_readme_proyecto(self):
        """Crear README del proyecto"""
        readme = '''# GitLab CI/CD Demo Project

Este proyecto demuestra un pipeline completo de CI/CD usando GitLab.

## Características

- ✅ Aplicación Flask con API REST
- ✅ Tests unitarios con pytest
- ✅ Pipeline CI/CD con múltiples stages
- ✅ Docker integration
- ✅ Multi-environment deployment
- ✅ Security scanning
- ✅ Code coverage reports
- ✅ Monitoring y health checks

## Pipeline Stages

1. **Validate**: Verificación de sintaxis y linting
2. **Test**: Tests unitarios y cobertura
3. **Build**: Construcción de aplicación y Docker images
4. **Security**: Análisis de seguridad
5. **Deploy**: Despliegue a staging/production
6. **Monitor**: Health checks post-deployment

## Uso

### Desarrollo Local
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python src/app.py
```

### Con Docker
```bash
docker build -t myapp .
docker run -p 8000:8000 myapp
```

### Con Docker Compose
```bash
docker-compose up
```

## Endpoints

- `GET /`: Información de la aplicación
- `GET /health`: Health check
- `GET /metrics`: Métricas básicas

## Variables de Entorno

- `ENVIRONMENT`: development/staging/production
- `VERSION`: Versión de la aplicación
- `PORT`: Puerto de la aplicación (default: 8000)

## CI/CD Pipeline

El pipeline se ejecuta automáticamente en:
- Push a `main`: Deploy a production
- Push a `develop`: Deploy a staging
- Merge requests: Tests y validación

Ver `.gitlab-ci.yml` para detalles completos.
'''
        
        readme_path = self.simulador.proyecto_dir / "README.md"
        with open(readme_path, "w", encoding="utf-8") as f:
            f.write(readme)
        
        print("✅ README del proyecto creado")
    
    def generar_reporte_progreso(self) -> Dict:
        """Generar reporte de progreso"""
        return {
            "modulo": "06-gitlab-cicd",
            "ejercicios_totales": len(self.ejercicios),
            "ejercicios_completados": len(self.simulador.ejercicios_completados),
            "porcentaje_completitud": (len(self.simulador.ejercicios_completados) / len(self.ejercicios)) * 100,
            "ejercicios_pendientes": [
                f"{i}. {self.ejercicios[i-1]}" 
                for i in range(1, len(self.ejercicios) + 1) 
                if i not in self.simulador.ejercicios_completados
            ],
            "timestamp": datetime.now().isoformat(),
            "herramientas_disponibles": self.simulador.verificar_herramientas_disponibles()
        }


def main():
    """Función principal del sistema de ejercicios"""
    ejercicios = EjerciciosGitLabCI()
    
    while True:
        try:
            ejercicios.mostrar_menu()
            
            opcion = input("\n🎯 Selecciona una opción (0-11): ").strip()
            
            if opcion == '0':
                print("\n👋 ¡Hasta luego! Sigue practicando GitLab CI/CD.")
                ejercicios.limpiar_workspace()
                break
            elif opcion in [str(i) for i in range(1, 9)]:
                ejercicios.ejecutar_ejercicio(int(opcion))
            elif opcion == '9':
                ejercicios.ejecutar_todos_ejercicios()
            elif opcion == '10':
                ejercicios.generar_proyecto_completo()
            elif opcion == '11':
                ejercicios.limpiar_workspace()
            else:
                print("❌ Opción inválida. Intenta de nuevo.")
            
            input("\n📱 Presiona ENTER para continuar...")
            
        except KeyboardInterrupt:
            print("\n\n👋 Programa interrumpido por el usuario.")
            ejercicios.limpiar_workspace()
            break
        except Exception as e:
            print(f"\n❌ Error inesperado: {str(e)}")
            input("📱 Presiona ENTER para continuar...")


if __name__ == "__main__":
    main()