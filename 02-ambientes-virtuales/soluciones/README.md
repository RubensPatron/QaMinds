# Soluciones del Módulo 02: Ambientes Virtuales

📄 **Implementación de referencia**:
[`gestor_ambientes_solucion.py`](gestor_ambientes_solucion.py) — versión pulida
de ``ambientes_practica.py`` con type hints, separación I/O ↔ lógica y
``subprocess.run(check=True)``.

Este módulo es **principalmente procedimental** (comandos shell), así
que no hay tanto código que "resolver" como flujo que dominar.

## 🎯 Checklist del estudiante

- [ ] Identificar dónde está `python` y `pip` en tu sistema
- [ ] Crear un venv: `python -m venv venv`
- [ ] Activarlo:
    - Bash/WSL: `source venv/bin/activate`
    - PowerShell: `.\venv\Scripts\Activate.ps1`
    - cmd: `venv\Scripts\activate.bat`
- [ ] Verificar que `which python` (o `where python`) apunta al venv
- [ ] Instalar un paquete y congelar: `pip install requests && pip freeze > requirements.txt`
- [ ] Desactivar: `deactivate`

## 🛠️ Implementación de referencia (`GestorAmbientes`)

El archivo `ambientes_practica.py` del módulo ya trae una implementación
completa. Estos son los puntos clave a **imitar** en tu código:

### `verificar_venv()` — detección robusta

```python
import sys

def verificar_venv() -> bool:
    # `sys.prefix != sys.base_prefix` funciona en Python 3.3+.
    return sys.prefix != sys.base_prefix
```

Alternativa menos recomendable:
`hasattr(sys, 'real_prefix')` (solo detecta `virtualenv`, no `venv`).

### `mostrar_info_python()` — portable

Usa `sys.version_info` (tupla) en vez de parsear `sys.version` (string):

```python
print(f"Python: {sys.version_info.major}.{sys.version_info.minor}")
print(f"Executable: {sys.executable}")
print(f"Prefix: {sys.prefix}")
```

### `crear_requirements_ejemplo()` — idempotente

Usa `subprocess.run(["pip", "freeze"], capture_output=True, text=True)`
y escribe a disco solo si hay cambios. Evita sobrescribir un
`requirements.txt` existente sin confirmación.

## 🐛 Errores comunes

1. **Activar con `source venv/bin/activate` en PowerShell** → falla.
   Cada shell tiene su script; consulta el checklist.
2. **`pip install` fuera del venv** → instala a nivel global, rompe
   otros proyectos. Verifica con `which pip` antes de cada install.
3. **Venvs relativos que no son portables** → `venv/` tiene rutas
   absolutas hardcodeadas. Nunca los subas a git (`.gitignore` ya los
   excluye).

## 📚 Para profundizar

- PEP 405 (venv): <https://peps.python.org/pep-0405/>
- `uv` y `poetry` como alternativas modernas a venv+pip.
