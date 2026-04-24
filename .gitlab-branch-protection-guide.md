# Configuración de GitLab - Branch Protection y Merge Request Policies

## 🎯 Objetivo

Configurar GitLab para proteger la rama `main` y asegurar calidad mediante:

- ❌ No push directo a `main`
- ✅ Obligar Merge Requests
- ✅ Pipeline CI/CD debe pasar
- ✅ Revisiones obligatorias

---

## 📋 CONFIGURACIÓN PASO A PASO

### 1️⃣ **BRANCH PROTECTION RULES**

#### Acceso a la configuración

1. Ve a tu proyecto en GitLab
2. **Settings** → **Repository**
3. **Protected branches**

#### Configuración para rama `main`

```text
Branch: main
Allowed to merge: Maintainers + Developers
Allowed to push: No one
Force push: ❌ Disable
Delete branch: ❌ Disable
```

**Configuración específica:**

- **Push**: `No one` (nadie puede hacer push directo)
- **Merge**: `Maintainers` o `Developers` según tu preferencia
- **Unprotect**: Solo `Maintainers`

### 2️⃣ **MERGE REQUEST REQUIREMENTS**

#### Acceso

1. **Settings** → **Merge requests**

#### Configuraciones obligatorias

**✅ Merge method:**

```text
Default: Merge commit
☑️ Enable "Delete source branch" by default
☑️ Enable merge only if pipeline succeeds
☑️ Enable merge only when all threads are resolved
```

**✅ Merge checks:**

```text
☑️ Pipelines must succeed
☑️ All threads must be resolved
☑️ Prevent merge conflicts using fast-forward merge
```

**✅ Required approvals (recomendado):**

```text
Approvals required: 1-2 (según tu equipo)
☑️ Prevent approval by author
☑️ Prevent approvals by users who add commits
☑️ Require approval from code owners
```

### 3️⃣ **PUSH RULES (GitLab Premium)**

#### Si tienes GitLab Premium/Ultimate

1. **Settings** → **Repository** → **Push rules**

```text
☑️ Prohibited file names: *.log, *.tmp, secrets.json
☑️ Required branch name pattern: ^(feature|hotfix|bugfix|release)\/.*
☑️ Deny deleting a tag
☑️ GitLab will check the author's email format
☑️ Prevent committing secrets to Git
```

### 4️⃣ **PIPELINE CONFIGURATION**

#### En tu `.gitlab-ci.yml` (ya configurado)

```yaml
# Quality gates ya configurados:
stages:
  - validate     # ✅ Conventional commits
  - lint         # ✅ Code quality
  - test         # ✅ Unit tests + BDD
  - security     # ✅ Bandit + pip-audit
  - build        # ✅ Docker + Package
  - integration  # ✅ Cross-module tests  
  - documentation# ✅ Docs validation
  - deploy       # ✅ Staging/Prod

# MR Quality Gate (ya incluido)
mr:quality-gate:
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
```

### 5️⃣ **WORKFLOW PROTECTION COMPLETO**

#### Configuración avanzada

1. **Settings** → **Merge requests** → **Merge request approvals**

```text
General approvals:
- Approvals required: 1-2
- ☑️ Prevent approval by author
- ☑️ Prevent approvals by users who add commits
- ☑️ Require approval from code owners (si usas CODEOWNERS)
- ☑️ Remove all approvals when commits are added to the source branch
```

---

## 🚀 RESULTADO FINAL

### ✅ **Workflow Protegido:**

1. **Developer** crea feature branch: `git checkout -b feature/nueva-funcionalidad`
2. **Developer** hace commits: `git commit -m "feat: add new feature"`
3. **Developer** push a branch: `git push origin feature/nueva-funcionalidad`
4. **Developer** crea Merge Request en GitLab
5. **Pipeline CI/CD** se ejecuta automáticamente (8 stages)
6. **Si pipeline falla** → MR bloqueado ❌
7. **Si pipeline pasa** → MR disponible para review ✅
8. **Reviewer** aprueba el MR
9. **Merge automático** a main (con pipeline success)

### ❌ **Lo que NO se puede hacer:**

```bash
git checkout main
git commit -m "direct commit"  
git push origin main           # ❌ RECHAZADO por GitLab
```

### ✅ **Flujo correcto:**

```bash
git checkout -b feature/improvement
git commit -m "feat: add improvement"
git push origin feature/improvement
# → Crear MR en GitLab
# → Esperar pipeline success
# → Obtener approval  
# → Merge automático
```

---

## 📱 CONFIGURACIÓN RÁPIDA (5 MINUTOS)

### **Configuración Mínima Esencial:**

1. **Protected Branches:**
   - `main` → Push: `No one`, Merge: `Developers`

2. **Merge Requests:**
   - ☑️ `Pipelines must succeed`
   - ☑️ `All threads must be resolved`
   - Approvals: `1 required`

3. **Ya tienes configurado:**
   - ✅ Pipeline completo en `.gitlab-ci.yml`
   - ✅ Quality gates funcionando
   - ✅ Conventional commits validation

### **Test de la configuración:**

```bash
# Esto debe fallar:
git push origin main  # ❌ remote: GitLab: You are not allowed to push code to protected branch main

# Esto debe funcionar:
git checkout -b test/protection
git push origin test/protection  # ✅ Crear MR → Pipeline → Merge
```

---

## ⚙️ CONFIGURACIONES OPCIONALES AVANZADAS

### **Code Owners (CODEOWNERS file):**

```bash
# En la raíz del proyecto
echo "* @tu-usuario @team-lead" > CODEOWNERS
git add CODEOWNERS
git commit -m "feat: add code owners for mandatory reviews"
```

### **Custom CI/CD variables para MR:**

```yaml
# Ya incluido en tu .gitlab-ci.yml
variables:
  FF_USE_FASTZIP: "true"  # Optimización
  ARTIFACT_COMPRESSION_LEVEL: "fast"
  CACHE_COMPRESSION_LEVEL: "fast"
```

### **Notificaciones automáticas:**

- **Settings** → **Integrations** → **Slack/Teams/Discord**
- Configure webhook URL para notificaciones de MR

---

## 🎯 RESUMEN EJECUTIVO

**CONFIGURACIÓN EN GITLAB (Interfaz Web):**

1. Settings → Repository → Protected branches: `main` con Push=`No one`
2. Settings → Merge requests → Enable `Pipelines must succeed`  
3. Opcional: Settings → Merge requests → Approvals required: `1`

**YA TIENES CONFIGURADO EN CÓDIGO:**

- ✅ Pipeline completo de 8 stages
- ✅ Quality gates en CI/CD
- ✅ Conventional commits validation
- ✅ Matrix testing Python 3.9-3.12
- ✅ Security scanning completo

**RESULTADO:** Branch `main` 100% protegida con calidad garantizada. 🛡️
