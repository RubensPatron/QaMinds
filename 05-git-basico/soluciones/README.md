# Soluciones del Módulo 05: Git básico

📄 **Demo ejecutable** del flujo mínimo (init → add → commit → branch
→ merge → log): [`git_workflow_solucion.sh`](git_workflow_solucion.sh).
Correr con ``bash git_workflow_solucion.sh``.

## 🎯 Flujo mínimo a dominar

```bash
git init                             # inicializar repo
git add <archivo>                    # stage
git add -A                           # stage todo
git commit -m "mensaje"              # commitear
git status                           # qué cambió
git log --oneline --graph --all      # historia visual
git diff                             # cambios sin stagear
git diff --staged                    # cambios stagear
```

## 🌿 Ramas

```bash
git branch feat/login                # crear
git checkout feat/login              # cambiar
git switch -c feat/login             # crear y cambiar (moderno)
git merge feat/login                 # mergear (con merge commit)
git rebase main                      # reescribir sobre main
git branch -d feat/login             # borrar mergeada
git branch -D feat/login             # borrar forzado
```

## 🔙 Deshacer

| Escenario                          | Comando                                |
| ---------------------------------- | -------------------------------------- |
| Descartar cambios sin stagear      | `git restore <archivo>`                |
| Unstagear un archivo               | `git restore --staged <archivo>`       |
| Deshacer último commit (mantener)  | `git reset --soft HEAD~1`              |
| Deshacer último commit (descartar) | `git reset --hard HEAD~1` ⚠️           |
| Revertir un commit público         | `git revert <sha>`                     |
| Recuperar trabajo perdido          | `git reflog` → `git checkout <sha>`    |

⚠️ **Nunca `reset --hard` con cambios sin commitear** que quieras
conservar. Si no estás seguro, primero `git stash`.

## 🤝 Colaboración

```bash
git clone <url>
git fetch                            # trae cambios sin mergear
git pull                             # fetch + merge
git pull --rebase                    # fetch + rebase (historia lineal)
git push
git push -u origin feat/algo         # primer push de una rama nueva
git push --force-with-lease          # push "seguro" tras rebase
```

## 📝 Buenos mensajes de commit

Conventional Commits:

```text
feat(auth): agregar login con OAuth
^^^^ ^^^^   ^^^^^^^^^^^^^^^^^^^^^^^^^^
type scope  descripción en imperativo

Más contexto si hace falta. Qué problema resolvías, qué
alternativas consideraste, qué queda pendiente.

Closes #123
```

Tipos comunes: `feat`, `fix`, `refactor`, `docs`, `test`, `chore`,
`style`, `perf`, `build`, `ci`.

## 🧹 Configuración recomendada

```bash
git config --global user.name "Tu Nombre"
git config --global user.email "tu@correo"
git config --global init.defaultBranch main
git config --global pull.rebase true          # pulls con rebase por defecto
git config --global core.autocrlf input       # Linux/Mac
git config --global core.autocrlf true        # Windows
```

## 🐛 Errores comunes

1. **"fatal: not a git repository"** → estás fuera del repo o no
   inicializaste con `git init`.
2. **Conflictos en `pull`** → lee los marcadores `<<<<<<<`, resuélvelos,
   `git add` y `git commit`.
3. **Commiteaste archivos grandes / secretos** → NO `git push`. Usa
   `git filter-repo` o `BFG` para limpiarlos. Rota los secretos.
4. **Rama `detached HEAD`** → hiciste `checkout <sha>` directo. Crea
   rama con `git switch -c rescate` para no perder cambios.

## 📚 Para profundizar

- <https://git-scm.com/book/en/v2> (gratis, indispensable)
- <https://learngitbranching.js.org/> (visualizador interactivo)
- `git` alias útiles en `~/.gitconfig`:

  ```ini
  [alias]
      st = status -sb
      lg = log --oneline --graph --all --decorate
      last = log -1 HEAD --stat
  ```
