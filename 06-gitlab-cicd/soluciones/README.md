# Soluciones del Módulo 06: GitLab CI/CD

📄 **Pipeline de referencia completo**:
[`solucion-ci.yml`](solucion-ci.yml) — lint + test + build con matriz
Python 3.12/3.13, cache de pip, `reports.junit` y artifacts de cobertura.

## 🎯 Pipeline mínimo funcional

```yaml
# .gitlab-ci.yml
image: python:3.12-slim

stages:
  - lint
  - test
  - build

variables:
  PIP_CACHE_DIR: "$CI_PROJECT_DIR/.cache/pip"

cache:
  paths:
    - .cache/pip
    - venv/

before_script:
  - python -m venv venv
  - source venv/bin/activate
  - pip install --upgrade pip
  - pip install -r requirements-dev.txt

lint:
  stage: lint
  script:
    - black --check .
    - flake8 .
    - mypy src/

test:
  stage: test
  script:
    - pytest --cov=src --cov-report=term --cov-report=xml
  coverage: '/TOTAL.*\s+(\d+%)$/'
  artifacts:
    reports:
      coverage_report:
        coverage_format: cobertura
        path: coverage.xml

build:
  stage: build
  script:
    - pip install build
    - python -m build
  artifacts:
    paths:
      - dist/
    expire_in: 7 days
  rules:
    - if: $CI_COMMIT_TAG                 # solo en tags
```

## 🧩 Patrones clave

### 1. Matrix builds (paralelizar)

```yaml
test:
  parallel:
    matrix:
      - PYTHON_VERSION: ["3.12", "3.13", "3.14"]
  image: python:$PYTHON_VERSION-slim
  script:
    - pytest
```

### 2. Reglas (`rules:`) en lugar de `only/except`

```yaml
deploy:production:
  rules:
    - if: $CI_COMMIT_BRANCH == "main"
      when: on_success
    - if: $CI_COMMIT_TAG
      when: manual
    - when: never
```

### 3. Artifacts vs cache

- **cache**: lo que puedes regenerar (pip packages, node_modules).
  Acelera pero no se confía en él.
- **artifacts**: lo que produces y quieres conservar (coverage, wheels,
  reportes). Se descargan entre jobs y se muestran en la UI.

### 4. `needs:` para pipelines DAG

Por defecto, stages son secuenciales. Con `needs:` defines qué jobs
pueden correr en cuanto sus dependencias terminan:

```yaml
lint:python:
  stage: lint
  script: ...

test:unit:
  stage: test
  needs: ["lint:python"]               # no espera todo el stage lint
  script: ...
```

### 5. Variables protegidas

Configura en **Settings → CI/CD → Variables**:

- `protected`: solo corren en ramas protegidas (main, tags).
- `masked`: no se imprimen en logs.

Úsalas para tokens, credenciales de deploy. **NUNCA en `.gitlab-ci.yml`.**

## 🧪 Debugging

| Problema                     | Solución                                     |
| ---------------------------- | -------------------------------------------- |
| Job falla sin explicación    | `CI_DEBUG_TRACE: "true"` temporalmente       |
| Cache no funciona            | Verifica paths absolutos; usa `$CI_PROJECT_DIR` |
| Permisos en docker           | `tags: [docker]`, `services: [docker:dind]`  |
| Pipeline lento               | `needs:` + `parallel:` + cache agresivo      |

## 🔐 Buenas prácticas

1. **Fail fast**: job `lint` antes de `test`, `test` antes de `build`.
2. **Pinear imágenes**: `python:3.12-slim`, no `python:latest`.
3. **`allow_failure: false` por defecto**; úsalo explícito donde sí es OK.
4. **`image:` por job** cuando un job necesita herramientas diferentes
   (node para docs, docker-dind para build).

## 🐛 Errores comunes

1. **Comando no existe** → la imagen base es `slim` sin `git`/`gpg`.
   Instala con `apt-get update && apt-get install -y git`.
2. **`apt-key` deprecated** → Debian 12 lo removió. Usa
   `gpg --dearmor -o /etc/apt/keyrings/<key>.gpg` + `signed-by=` en el
   `.list`.
3. **ESLint/tooling cambió de versión mayor** → pinea: `npm i eslint@8.57.1`.

## 📚 Para profundizar

- <https://docs.gitlab.com/ee/ci/yaml/>
- `glab ci lint` — valida sintaxis local sin push
- `.gitlab-ci-local` — ejecuta pipelines en tu máquina
