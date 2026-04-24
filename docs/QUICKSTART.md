# 🚀 Quickstart — 15 minutos al primer check verde

Guía mínima para pasar de **repo clonado → primer módulo evaluado**
en menos de 15 minutos. Si algo falla, salta a [Troubleshooting](#-troubleshooting).

> **Requisitos previos**: Python **3.12+**, Git, una terminal
> (PowerShell, bash o zsh). Nada más.

## 🛣️ Elige tu camino

| Camino | Cuándo usarlo | Tiempo |
|--------|---------------|--------|
| **A. Automatizado** (`scripts/setup_inicial.py`) | Primera vez, máquina limpia, quieres todo listo de una. | ≈8 min |
| **B. Manual** (5 pasos) | Quieres entender cada pieza, ya tienes venv, o el automático falló. | ≈15 min |

### Camino A: Automatizado (recomendado)

```bash
git clone https://gitlab.com/jpgarduno-cursos/python.git curso-python
cd curso-python
python scripts/setup_inicial.py        # crea venv, instala deps, configura git hooks
# Luego:
#   Linux/Mac:           source venv/bin/activate
#   Git Bash (Windows):  source venv/Scripts/activate
#   PowerShell:          venv\Scripts\Activate.ps1
python -m evaluador
```

Salta directo a [📊 Qué significa cada estado](#-qué-significa-cada-estado).
Si `scripts/setup_inicial.py` falla, usa el camino manual y revisa
[Troubleshooting](#-troubleshooting).

---

## ⏱️ Camino B: Los 5 pasos manuales

### 1. Clonar (≈1 min)

```bash
git clone https://gitlab.com/jpgarduno-cursos/python.git curso-python
cd curso-python
```

### 2. Crear y activar venv (≈2 min)

```bash
python -m venv venv
```

Activar según tu shell:

| Shell                 | Comando                          |
| --------------------- | -------------------------------- |
| bash / zsh (Linux/Mac) | `source venv/bin/activate`       |
| PowerShell (Windows)  | `venv\Scripts\Activate.ps1`      |
| cmd.exe (Windows)     | `venv\Scripts\activate.bat`      |
| Git Bash (Windows)    | `source venv/Scripts/activate`   |

Verifica:

```bash
python -c "import sys; print(sys.prefix != sys.base_prefix)"
# Debe imprimir: True
```

### 3. Instalar dependencias (≈3 min)

Para **solo correr el evaluador**, no necesitas nada (usa stdlib).

Para **desarrollar / correr tests** del curso:

```bash
pip install --upgrade pip
pip install -r requirements-master.txt
```

> Si no vas a usar Appium/Android, puedes saltarte
> `requirements-master.txt` e instalar por módulo conforme avances.

### 4. Correr el evaluador (≈1 min)

```bash
python -m evaluador
```

Deberías ver el reporte de los 9 módulos con un **100% global**
(las implementaciones de referencia están incluidas). Si quieres
empezar desde cero, borra tus soluciones en los ejercicios y vuelve
a correrlo para ver los checks fallar en rojo: esa es tu "línea base
personal".

Variantes útiles:

```bash
python -m evaluador 01-python-basico    # un solo módulo
python -m evaluador --quiet             # solo resumen
python -m evaluador --json              # genera progreso.json
python -m evaluador --strict            # sale con código != 0 si falla
```

### 5. Abrir el primer módulo (≈1 min)

```bash
cd 01-python-basico
cat README.md          # Linux/Mac
type README.md         # Windows cmd
Get-Content README.md  # PowerShell
```

Lee el README del módulo, haz los ejercicios, y cuando estés listo:

```bash
cd ..
python -m evaluador 01-python-basico
```

Itera hasta que todos los checks del módulo estén en verde ✅.
Solo entonces revisa `01-python-basico/soluciones/` y pasa al
módulo siguiente.

## 📊 Qué significa cada estado

| Icono | Estado  | Significado                                            |
| :---: | ------- | ------------------------------------------------------ |
|  ✅   | PASS    | El check se cumple.                                    |
|  ❌   | FAIL    | El código llegó a correr pero no hace lo esperado.     |
|  💥   | ERROR   | El código no pudo importarse / tiró una excepción.     |
|  ⏭   | SKIP    | No aplica aún (suele ser por dependencias opcionales). |
|  🟡   | partial | En competencias: algunos checks ligados pasan y otros no. |

Para detalles de pesos, categorías y competencias, consulta
[docs/RUBRICA.md](docs/RUBRICA.md).

## 🗺️ Orden recomendado de estudio

1. `01-python-basico` — si es tu primera vez con Python.
2. `02-ambientes-virtuales` — imprescindible antes de instalar paquetes.
3. `02.5-pre-commit-y-linting` — herramientas de calidad.
4. `03-pip-y-paquetes` — empaquetado.
5. `04-behave-bdd` — testing BDD.
6. `05-git-basico` y `06-gitlab-cicd` — control de versiones + CI/CD.
7. `07-appium-mobile-testing` y `08-android-studio` — móvil (opcional).

Dentro de cada módulo:

```text
<módulo>/
├── README.md            ← Empieza aquí
├── ejercicio_*.py       ← Los ejercicios que debes resolver
├── checks.py            ← Lo que el evaluador validará (léelo sin trampa)
└── soluciones/          ← ⚠️ Solo después de intentar
```

## 🛟 Troubleshooting

### `python: command not found`

- Linux/Mac: prueba `python3`.
- Windows: instala Python desde
  <https://www.python.org/downloads/> y marca **"Add Python to PATH"**
  durante la instalación.

### Activación del venv falla en PowerShell

```powershell
# Permite ejecutar scripts locales solo para tu usuario
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

Luego reintenta `venv\Scripts\Activate.ps1`.

### `ModuleNotFoundError: No module named 'evaluador'`

Estás corriéndolo desde otra carpeta. Asegúrate de estar en la
**raíz del repo** (`curso-python/`, donde está `pyproject.toml`).

### `pip install` tarda o falla

```bash
pip install --upgrade pip
pip install --index-url https://pypi.org/simple/ -r requirements-master.txt
```

Si estás detrás de un proxy corporativo, configúralo con
`HTTP_PROXY` / `HTTPS_PROXY`.

### El evaluador muestra 💥 en vez de ❌

Es un error de importación. Corre el archivo del ejercicio
directamente para ver el error real:

```bash
python 01-python-basico/ejercicio_calculadora.py
```

### Windows: los caracteres `█ ░ ✅` se ven como `?`

Tu terminal no soporta UTF-8. Ejecuta una vez:

```powershell
chcp 65001
```

O usa Windows Terminal (recomendado) en vez de `cmd.exe` clásico.

### `pre-commit` falla en el primer commit

Es normal la primera vez: instala los hooks en cada entorno.

```bash
pre-commit install            # instala los hooks git locales
pre-commit run --all-files    # corre todo manualmente
```

Si un hook modifica archivos (black/isort normalmente hacen eso),
vuelve a `git add` los cambios y commit de nuevo.

### `commitlint` rechaza mi commit

El título debe seguir [Conventional Commits](https://www.conventionalcommits.org/):
`tipo(scope): mensaje`, minúsculas, sin punto final. Ejemplos válidos:

```text
feat(evaluador): agrega check de docstrings
fix(ci): corrige ruta del reporte JUnit
docs(rubrica): clarifica categoría competencia
```

Tipos aceptados: `feat`, `fix`, `docs`, `style`, `refactor`, `test`,
`chore`, `perf`, `ci`, `build`, `revert`.

### `pip-audit` reporta vulnerabilidades

1. Revisa la recomendación que imprime (usualmente un bump de versión).
2. Actualiza `requirements-master.txt` (o el del proyecto) al mínimo
   seguro.
3. Si no hay fix upstream, documenta la decisión en el PR.

### `scripts/validate_course.py` falla pero todo parece bien

```bash
python scripts/validate_course.py --validate-only
cat validation-report.xml    # mira exactamente qué caso falló
```

Cada falla tiene un `<failure message="...">` con el detalle.

## 🎯 Siguiente paso

Cuando termines el Quickstart, consulta:

- [`README.md`](README.md) — descripción completa del curso.
- [`docs/NAVEGACION.md`](docs/NAVEGACION.md) — mapa de toda la documentación.
- [`docs/INDICE_DOCUMENTACION.md`](docs/INDICE_DOCUMENTACION.md) — índice por tema.

¡Éxito! 🐍
