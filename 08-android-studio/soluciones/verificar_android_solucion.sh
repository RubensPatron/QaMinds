#!/usr/bin/env bash
# Solución de referencia: verificador de instalación Android (Módulo 08).
#
# Corre checks rápidos sobre la instalación de Android Studio / SDK
# y reporta qué falta. Sirve como ejemplo de script idempotente de
# validación + como checklist ejecutable.
#
# Uso:
#   bash verificar_android_solucion.sh
#
# Salida: 0 si todo OK, 1 si falta algo crítico.
set -uo pipefail

ok=0
fail=0

check() {
  # $1: descripción ; $2: comando a evaluar
  if eval "$2" >/dev/null 2>&1; then
    printf '  ✅ %s\n' "$1"
    ok=$((ok + 1))
  else
    printf '  ❌ %s\n' "$1"
    fail=$((fail + 1))
  fi
}

echo "🔍 Verificando entorno Android..."

# ── Variables de entorno ─────────────────────────────────────────────
echo
echo "Variables de entorno:"
check "ANDROID_HOME está definido"     '[[ -n "${ANDROID_HOME:-}" ]]'
check "ANDROID_HOME existe en disco"   '[[ -d "${ANDROID_HOME:-/does/not/exist}" ]]'

# ── Herramientas CLI ─────────────────────────────────────────────────
echo
echo "Herramientas de línea de comandos:"
check "adb en PATH"                    'command -v adb'
check "emulator en PATH"               'command -v emulator'
check "sdkmanager en PATH"             'command -v sdkmanager'
check "avdmanager en PATH"             'command -v avdmanager'

# ── SDK ──────────────────────────────────────────────────────────────
echo
echo "SDK components:"
check "platform-tools dir existe"      '[[ -d "${ANDROID_HOME:-}/platform-tools" ]]'
check "emulator dir existe"            '[[ -d "${ANDROID_HOME:-}/emulator" ]]'
check "Al menos un platform instalado" '[[ -n "$(ls -A "${ANDROID_HOME:-}/platforms" 2>/dev/null || true)" ]]'

# ── Runtime ──────────────────────────────────────────────────────────
echo
echo "Runtime (requiere emulador/device conectado):"
check "adb server responde"            'adb devices | tail -n +2 | grep -q "."'

# ── Summary ──────────────────────────────────────────────────────────
total=$((ok + fail))
echo
printf "📊 Resultado: %d/%d OK\n" "$ok" "$total"

if [[ $fail -gt 0 ]]; then
  echo
  echo "Pasos típicos para arreglar fallos:"
  echo "  1. Instalar Android Studio y abrir SDK Manager."
  echo "  2. Instalar SDK Platform-Tools, un Platform (API 34+) y un emulator image."
  echo "  3. Exportar:"
  echo "       export ANDROID_HOME=\$HOME/Android/Sdk"
  echo "       export PATH=\$PATH:\$ANDROID_HOME/platform-tools:\$ANDROID_HOME/emulator"
  echo "  4. Crear AVD: avdmanager create avd -n test -k 'system-images;android-34;google_apis;x86_64'"
  echo "  5. adb start-server && adb devices"
  exit 1
fi

echo "✅ Entorno Android listo."
