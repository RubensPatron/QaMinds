#!/usr/bin/env bash
# Solución de referencia: flujo git mínimo (Módulo 05).
#
# Crea un repo de ejemplo en un directorio temporal, ejecuta el flujo
# canónico (init → add → commit → branch → merge → log) y lo borra al
# final. Sirve como "demo ejecutable" y como plantilla.
#
# Uso:
#   bash git_workflow_solucion.sh [DIR_OPCIONAL]
#
# Si no pasas DIR, usa un mktemp -d.
set -euo pipefail

WORKDIR="${1:-$(mktemp -d)}"
cleanup() { if [[ "${1:-keep}" != "keep" ]]; then rm -rf "$WORKDIR"; fi; }

# ───────────────────────────────────────────────────────────────────────
echo "📂 Workdir: $WORKDIR"
cd "$WORKDIR"

# 1) init --------------------------------------------------------------
git init -b main -q
git config user.email "demo@curso.local"
git config user.name  "Demo Estudiante"

# 2) primer commit -----------------------------------------------------
echo "# demo repo" > README.md
git add README.md
git commit -q -m "feat: primer commit con README"

# 3) feature branch + cambio -------------------------------------------
git switch -c feat/saludo -q
cat > saludo.txt <<'EOF'
Hola desde la rama feat/saludo.
EOF
git add saludo.txt
git commit -q -m "feat(saludo): agrega saludo.txt"

# 4) volver a main y fast-forward merge --------------------------------
git switch main -q
git merge --ff-only feat/saludo -q
git branch -d feat/saludo -q

# 5) branch con merge 3-way --------------------------------------------
git switch -c feat/extras -q
echo "nota 1" >> saludo.txt
git commit -qam "feat(saludo): agrega nota 1"
git switch main -q
echo "cambio en main" >> README.md
git commit -qam "docs: actualiza README en main"
git merge feat/extras -q -m "merge: feat/extras -> main" || {
  echo "⚠️  conflicto simulado — resolver antes de continuar"
  exit 1
}

# 6) inspección --------------------------------------------------------
echo
echo "🪵 Historial:"
git log --oneline --graph --all --decorate

echo
echo "📊 Status final:"
git status --short --branch

echo
echo "✅ Flujo completado en $WORKDIR"

# Limpieza solo si se pasó "clean" como 2do arg.
cleanup "${2:-keep}"
