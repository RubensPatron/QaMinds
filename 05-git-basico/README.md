# 🌿 Módulo 5: Git Básico ✅ COMPLETADO

> **Estado**: ✅ **MÓDULO COMPLETADO** - Control de versiones y colaboración implementados.
> **Progreso del Curso**: 5/8 módulos principales | 🎯 Herramientas de colaboración profesional

## 📖 Objetivos

- ✅ Entender los conceptos fundamentales de control de versiones
- ✅ Dominar comandos básicos y avanzados de Git
- ✅ Gestionar branches y merges eficientemente
- ✅ Colaborar en proyectos usando Git
- ✅ Resolver conflictos y gestionar el historial

## ❓ ¿Qué es Git

**Git** es un sistema de control de versiones distribuido que permite:

- 📚 **Historial completo** de cambios en código
- 🌿 **Branches** para desarrollo paralelo
- 👥 **Colaboración** entre múltiples desarrolladores
- ⏪ **Reversión** de cambios problemáticos
- 🏷️ **Etiquetado** de versiones

## 🚀 Configuración Inicial

### Instalación

```bash
# Windows: Descargar desde https://git-scm.com
# Linux: sudo apt install git
# Mac: brew install git

# Verificar instalación
git --version
```

### Configuración Global

```bash
# Identidad (OBLIGATORIO antes del primer commit)
git config --global user.name "Tu Nombre"
git config --global user.email "tu.email@ejemplo.com"

# Editor por defecto
git config --global core.editor "code --wait"  # VS Code
git config --global core.editor "nano"         # Nano

# Configuración de line endings
git config --global core.autocrlf true   # Windows
git config --global core.autocrlf input  # Mac/Linux

# Ver configuración actual
git config --list
```

## 🚀 Inicio Rápido

✅ **Si ejecutaste `python scripts/setup_inicial.py`, Git ya está configurado!**

**Para verificar tu entorno:**

```bash
# 🆕 Verificar ambiente virtual automáticamente
python init_module.py

# Verificar Git
git --version
git config --list
```

### Comandos Básicos

### Crear y Clonar Repositorios

```bash
# Inicializar nuevo repositorio
git init
git init mi-proyecto  # Con nombre específico

# Clonar repositorio existente
git clone https://github.com/usuario/repositorio.git
git clone https://github.com/usuario/repo.git mi-carpeta

# Estado del repositorio
git status
git status -s  # Formato corto
```

### Agregar y Confirmar Cambios

```bash
# Agregar archivos al staging area
git add archivo.txt
git add *.py           # Todos los archivos .py
git add .             # Todos los archivos modificados
git add -A            # Todos los archivos (incluyendo eliminados)

# Ver diferencias
git diff              # Cambios no agregados
git diff --staged     # Cambios en staging area

# Confirmar cambios
git commit -m "Mensaje del commit"
git commit -a -m "Commit directo (sin add)"  # Solo archivos ya tracked

# Modificar último commit
git commit --amend -m "Nuevo mensaje"
```

### Ver Historial

```bash
# Historial básico
git log
git log --oneline
git log --graph --oneline --all

# Historial detallado
git log --stat        # Con estadísticas
git log -p           # Con diferencias completas
git log --since="2 weeks ago"
git log --author="Nombre"

# Historial de un archivo específico
git log -p archivo.txt
```

## 🌿 Trabajar con Branches

### Gestión de Branches

```bash
# Listar branches
git branch            # Locales
git branch -r         # Remotos  
git branch -a         # Todos

# Crear branch
git branch nueva-feature
git checkout -b nueva-feature  # Crear y cambiar

# Cambiar de branch
git checkout main
git checkout nueva-feature
git switch main       # Comando más nuevo

# Eliminar branch
git branch -d feature-completada    # Solo si está merged
git branch -D feature-experimental  # Forzar eliminación
```

### Merging

```bash
# Merge básico
git checkout main
git merge nueva-feature

# Merge sin fast-forward (siempre crear commit de merge)
git merge --no-ff nueva-feature

# Ver branches merged
git branch --merged
git branch --no-merged
```

## 🔄 Trabajo con Repositorios Remotos

### Configurar Remotos

```bash
# Agregar remote
git remote add origin https://github.com/usuario/repo.git
git remote add upstream https://github.com/original/repo.git

# Ver remotos
git remote -v

# Cambiar URL de remote
git remote set-url origin https://github.com/nuevo/repo.git
```

### Sincronizar con Remote

```bash
# Descargar cambios (sin hacer merge)
git fetch origin
git fetch --all

# Descargar y hacer merge
git pull origin main
git pull              # Si hay tracking configurado

# Subir cambios
git push origin main
git push -u origin nueva-feature  # Primera vez con tracking
git push              # Si hay tracking configurado

# Subir tags
git push --tags
```

## 🏷️ Tags y Releases

### Crear y Gestionar Tags

```bash
# Tag ligero
git tag v1.0

# Tag anotado (recomendado)
git tag -a v1.0 -m "Versión 1.0"

# Tag en commit específico
git tag -a v1.0 9fceb02 -m "Versión 1.0"

# Listar tags
git tag
git tag -l "v1.*"

# Ver información de tag
git show v1.0

# Eliminar tag
git tag -d v1.0                    # Local
git push origin --delete tag v1.0  # Remote
```

## 🔧 Comandos Intermedios

### Stashing (Guardar Trabajo Temporal)

```bash
# Guardar cambios temporalmente
git stash
git stash -m "Mensaje descriptivo"
git stash -u  # Incluir archivos untracked

# Ver stashes
git stash list

# Aplicar stash
git stash pop     # Aplicar y eliminar
git stash apply   # Solo aplicar
git stash apply stash@{2}  # Stash específico

# Eliminar stash
git stash drop stash@{0}
git stash clear  # Todos los stashes
```

### Reset y Revert

```bash
# Deshacer cambios (CUIDADO CON ESTOS COMANDOS)
git reset --soft HEAD~1   # Deshace commit, mantiene cambios en staging
git reset --mixed HEAD~1  # Deshace commit y staging, mantiene archivos
git reset --hard HEAD~1   # ELIMINA COMPLETAMENTE el commit

# Revert (más seguro)
git revert HEAD           # Crea commit que deshace el anterior
git revert abc123         # Revert commit específico
```

### Rebase (Avanzado)

```bash
# Rebase básico
git rebase main           # Re-aplicar commits de branch actual sobre main

# Rebase interactivo
git rebase -i HEAD~3      # Editar últimos 3 commits
# Opciones: pick, reword, edit, squash, drop

# Durante rebase con conflictos
git add archivo-resuelto.txt
git rebase --continue

# Abortar rebase
git rebase --abort
```

## 🚨 Resolución de Conflictos

### Cuando Ocurren Conflictos

```bash
# Durante merge o pull
git status  # Ver archivos en conflicto

# Los archivos tendrán marcas:
# <<<<<<< HEAD
# Tu versión
# =======
# Versión del otro branch
# >>>>>>> branch-name
```

### Resolver Conflictos

```bash
# 1. Editar archivos manualmente
# 2. Eliminar marcas de conflicto
# 3. Agregar archivos resueltos
git add archivo-resuelto.txt

# 4. Completar merge
git commit  # Si es merge
git rebase --continue  # Si es rebase

# Herramientas de merge
git mergetool
git config --global merge.tool vimdiff
```

## 📁 .gitignore

### Archivo .gitignore

```gitignore
# Dependencias
node_modules/
__pycache__/
*.pyc
.env

# IDEs
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Build
dist/
build/
*.log

# Específico del proyecto
config/secrets.json
uploads/
```

### Comandos Relacionados

```bash
# Ver qué archivos serían ignorados
git status --ignored

# Forzar agregar archivo ignorado
git add -f archivo-importante.log

# Dejar de trackear archivo (mantener en disco)
git rm --cached archivo-sensible.txt
```

## 🎯 Flujos de Trabajo

### Git Flow Básico

```bash
# 1. Crear feature branch
git checkout -b feature/nueva-funcionalidad

# 2. Desarrollar y hacer commits
git add .
git commit -m "Implementar nueva funcionalidad"

# 3. Sincronizar con main
git checkout main
git pull origin main

# 4. Merge feature
git checkout feature/nueva-funcionalidad
git rebase main  # Opcional: para historial limpio
git checkout main
git merge feature/nueva-funcionalidad

# 5. Limpiar
git branch -d feature/nueva-funcionalidad
git push origin main
```

### Colaboración con Forks

```bash
# 1. Fork en GitHub/GitLab
# 2. Clonar tu fork
git clone https://github.com/tu-usuario/proyecto-fork.git

# 3. Agregar upstream
git remote add upstream https://github.com/original/proyecto.git

# 4. Sincronizar con original
git fetch upstream
git checkout main
git merge upstream/main

# 5. Crear feature branch
git checkout -b mi-contribucion

# 6. Desarrollar y push
git push origin mi-contribucion

# 7. Crear Pull Request en la interfaz web
```

## ⚠️ Buenas Prácticas

### ✅ DO

- **Commits pequeños** y frecuentes
- **Mensajes descriptivos** de commit
- **Pull antes de push** para evitar conflictos
- **Branches** para cada feature/bugfix
- **Tags** para versiones importantes

### ❌ DON'T

- No hagas **commits gigantes**
- No uses mensajes **vagos** ("fix", "update")
- No hagas **push --force** en branches compartidos
- No comitees **archivos sensibles** (passwords, keys)
- No trabajes **directamente en main**

## 📚 Comandos de Referencia Rápida

```bash
# Setup
git config --global user.name "Nombre"
git config --global user.email "email@ejemplo.com"

# Básicos
git init / git clone URL
git add . / git commit -m "mensaje"
git status / git log --oneline

# Branches
git branch / git checkout -b nombre
git merge branch / git branch -d branch

# Remote
git remote add origin URL
git push -u origin main
git pull origin main

# Stash
git stash / git stash pop
git stash list / git stash clear
```

## 🎯 Ejercicios Prácticos

1. **Repositorio Personal**: Crear repo con historial de commits
2. **Colaboración**: Simular trabajo en equipo con branches
3. **Conflictos**: Crear y resolver conflictos intencionalmente
4. **Git Flow**: Implementar flujo completo de desarrollo

## ⏱️ Tiempo Estimado: 1-2 semanas

---

**Archivo siguiente**: `../06-gitlab-ci-cd/README.md`

## 💡 Soluciones de referencia

Cuando hayas intentado resolver los ejercicios por tu cuenta (¡o te hayas
implementación de referencia con notas de diseño, errores comunes y
enlaces para profundizar.

> ⚠️ Evita leerlas antes de intentar. El aprendizaje real está en el proceso
> de equivocarse, no en copiar la respuesta correcta.
