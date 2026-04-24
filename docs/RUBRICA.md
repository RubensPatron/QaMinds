# 📏 Rúbrica de Evaluación

Documento transparente de **qué** se evalúa, **cuánto pesa** y
**qué criterios** usa el evaluador automatizado del curso.

> Fuente única de verdad: los archivos `checks.py` de cada módulo
> y el paquete [`evaluador/`](../evaluador/). Este documento resume y
> traduce esos checks a lenguaje humano.

## 🎯 Escala global

El curso tiene **120 puntos** repartidos en 9 módulos. Cada check
cuenta con un peso entero (1-5 puntos). El porcentaje final se
calcula sobre el total ganado.

| Franja    | Calificación | Significado                                       |
| --------- | ------------ | ------------------------------------------------- |
| **≥ 90%** | Excelente    | Dominio sólido. Puedes explicar, no solo aprobar. |
| 80-89%    | Bien         | Conceptos entendidos, algunos detalles pendientes.|
| 50-79%    | Incompleto   | Avance parcial; falta reforzar competencias.      |
| < 50%     | Insuficiente | Vuelve al README del módulo antes de continuar.   |

**Umbral de "módulo aprobado": 80%** (el evaluador cuenta
`modules_passing` con esta regla).

## ⚖️ Peso por módulo

| Módulo                          | Pts | % del curso | Nivel     |
| ------------------------------- | :-: | :---------: | --------- |
| 01-python-basico                | 39  | 32.5%       | Básico    |
| 02-ambientes-virtuales          | 10  |  8.3%       | Básico    |
| 02.5-pre-commit-y-linting       | 14  | 11.7%       | Básico    |
| 03-pip-y-paquetes               |  8  |  6.7%       | Básico    |
| 04-behave-bdd                   | 14  | 11.7%       | Intermedio|
| 05-git-basico                   |  7  |  5.8%       | Intermedio|
| 06-gitlab-cicd                  |  8  |  6.7%       | Intermedio|
| 07-appium-mobile-testing        | 11  |  9.2%       | Avanzado  |
| 08-android-studio               |  9  |  7.5%       | Avanzado  |
| **Total**                       |**120**|**100%**   |           |

El módulo 01 pesa más porque sienta las bases sobre las que
descansan todos los demás.

## 🧭 Categorías de checks

Cada check está etiquetado con una de estas 5 categorías. Ayudan a
entender **qué tipo** de habilidad se está midiendo:

| Categoría         | Qué mide                                                       | Ejemplo                                      |
| ----------------- | -------------------------------------------------------------- | -------------------------------------------- |
| `existencia`      | El archivo/función/clase/constante está donde debe.            | `ejercicio_calculadora.py` define `sumar()`. |
| `funcionalidad`   | El código hace lo correcto con entradas normales.              | `sumar(2, 3) == 5`.                          |
| `edge`            | Maneja casos borde o errores esperados.                        | `dividir(1, 0)` lanza `ValueError`.          |
| `competencia`     | Uso explícito de una herramienta o concepto del temario.       | `pyproject.toml` declara `[tool.black]`.     |

> Nota: una categoría `calidad` (estilo, docstrings, type hints) está
> reservada para una iteración futura; por ahora no tiene puntos
> asignados porque la calidad de código la imponen pre-commit y CI
> (black, isort, flake8, pylint, bandit) como _gate_ binario, no como
> rubro calificable dentro del evaluador.

### Distribución por categoría (% del curso)

| Categoría         | Puntos | %     |
| ----------------- | :----: | :---: |
| `existencia`      | 43     | 35.8% |
| `funcionalidad`   | 60     | 50.0% |
| `edge`            |  5     |  4.2% |
| `competencia`     | 12     | 10.0% |

> La categoría `calidad` no suma puntos (0 checks asignados); ver
> nota arriba.

> Diseño pedagógico: la mitad del peso está en que el código **haga
> lo correcto**, no solo en que exista. Los casos borde son el
> 4.2% — suficiente para penalizar olvidarlos, no tanto como para
> que un estudiante se quede atorado en ellos.

## 📚 Competencias por módulo

El evaluador agrega los checks en **competencias**: conjuntos de
conocimientos que se acreditan cuando todos los checks ligados
a esa competencia pasan. Un estudiante puede tener el mismo módulo
al 80% pero con distintas competencias acreditadas.

Estado de una competencia:

- ✅ `ok` — todos los checks de esa competencia pasaron.
- 🟡 `partial` — al menos uno pasó, al menos uno falló.
- ❌ `fail` — ninguno pasó.

### 01-python-basico (15 competencias)

`archivos`, `collections.Counter`, `diccionarios`, `estado-mutable`,
`estructura-modulo`, `funciones`, `json`, `manejo-errores`,
`metricas`, `normalizacion`, `numeros-float`, `oop-basica`,
`operadores`, `strings`, `validacion-entrada`.

### 02-ambientes-virtuales (5)

`estructura-modulo`, `oop-basica`, `python-version`, `sys-module`,
`venv`.

### 02.5-pre-commit-y-linting (14)

`black`, `clean-code`, `estructura-modulo`, `flake8`, `ini-config`,
`isort`, `mypy`, `oop-basica`, `pre-commit`, `pylint`,
`pyproject-toml`, `refactor`, `type-hints`, `yaml`.

### 03-pip-y-paquetes (6)

`empaquetado`, `estructura-modulo`, `instalacion-paquetes`,
`oop-basica`, `pip`, `requirements`.

### 04-behave-bdd (10)

`bdd`, `behave`, `data-driven-testing`, `ejemplos`,
`estructura-modulo`, `estructura-proyecto`, `gherkin`, `hooks`,
`oop-basica`, `step-definitions`.

### 05-git-basico (4)

`estructura-modulo`, `estructura-script`, `git-simulator`,
`oop-basica`.

### 06-gitlab-cicd (6)

`ejemplos`, `estructura-modulo`, `gitlab-ci`, `oop-basica`,
`pipelines`, `yaml`.

### 07-appium-mobile-testing (8)

`appium`, `capabilities`, `driver-pattern`, `ejemplos`,
`estructura-modulo`, `oop-basica`, `page-objects`,
`patrones-diseno`.

### 08-android-studio (5)

`android-studio`, `ejemplos`, `estructura-modulo`,
`estructura-script`, `oop-basica`.

## 🔍 Cómo leer un reporte

Al correr `python -m evaluador`, verás algo así:

```text
▶ 01-python-basico
  ──────────────────
  ✅ Existe ejercicio_calculadora.py (1pt)
  ❌ Función sumar(a, b) retorna a+b (2pt)
       → Se esperaba 5 y se obtuvo 6
       💡 Revisa la lógica del operador +
  ...

  Score: 36/39 (92.3%)  35✅  3❌  0💥  1⏭
  Competencias:
    ✅ funciones
    🟡 manejo-errores
    ❌ validacion-entrada
```

Interpretación:

- El **score** es lo que cuenta para tu calificación.
- Las **competencias** te dicen **qué sigue estudiando**.
- El ícono a la izquierda del check es tu **próximo objetivo**
  si quieres subir el score: arregla los ❌ antes que los 💥
  (ERROR = el código ni siquiera corre).

## 🧪 Reproducibilidad

La rúbrica es **determinista**: corre lo mismo en tu máquina, en
CI, y en la máquina del compañero.

```bash
python -m evaluador --json        # genera progreso.json
python -m evaluador --strict      # sale con código !=0 si falla
```

En CI (`test:modules`), un MR no puede mergearse si el reporte baja
del umbral de cualquier módulo. Esto protege la rama `main`: las
soluciones de referencia **siempre** están al 100% ahí.

## ❓ Preguntas frecuentes

**¿Por qué el módulo 01 pesa tanto?**
Porque todo lo demás lo asume. Si no dominas listas, diccionarios,
funciones y excepciones, behave/pip/appium serán frustrantes.

**¿Cuento todas las competencias, o solo las de los checks que pasan?**
Solo cuentan para tu porcentaje los **pesos** de los checks que
pasan. Las competencias son un resumen cualitativo paralelo: te
dicen **por dónde atacar**, no suman puntos extra.

**¿Puedo sugerir cambios a la rúbrica?**
Sí: abre un MR modificando el `checks.py` del módulo correspondiente.
Ver `CONTRIBUTING.md` (no existe aun en el repo) o documenta el
"porqué" en la descripción del MR.

**¿Qué pasa si un check está obsoleto o es injusto?**
Márcalo como `Estado.SKIP` vía `SkipCheck("razón")` dentro de su
función, con comentario explicando la situación y link al issue
donde se discute arreglarlo.
