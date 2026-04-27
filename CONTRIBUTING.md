# Guía de contribución

¡Gracias por tu interés en mejorar este curso! Este documento describe cómo
contribuir cambios al material.

## Antes de empezar

1. Lee [docs/QUICKSTART.md](docs/QUICKSTART.md) para preparar tu entorno local
   (Python 3.12+, dependencias, pre-commit).
2. Revisa el [índice de documentación](docs/INDICE_DOCUMENTACION.md) y la
   [rúbrica](docs/RUBRICA.md) si tu cambio afecta material evaluable.
3. Para cambios grandes (nueva sección, refactor mayor) abre primero un
   issue describiendo la propuesta antes de codear.

## Flujo de trabajo

1. **Crea una rama desde `main`** con un nombre descriptivo:
   - `feat/<descripcion-corta>` para nuevas funcionalidades.
   - `fix/<descripcion-corta>` para correcciones.
   - `docs/<descripcion-corta>` para cambios de documentación.
   - `chore/<descripcion-corta>` para limpieza, dependencias o tooling.
2. **Haz commits pequeños y enfocados.**
3. **Asegúrate de que pre-commit pase** localmente:
   `pre-commit run --all-files`.
4. **Abre un Merge Request** apuntando a `main` con descripción clara del
   cambio y referencia a issues relacionados.

## Convenciones de commit

Este repositorio usa [Conventional Commits](https://www.conventionalcommits.org/)
y los valida con `commitlint`. El formato es:

```text
<tipo>(<scope opcional>): <descripcion en minusculas, sin punto final>

<cuerpo opcional, lineas de hasta 100 chars>

<footer opcional>
```

**Tipos permitidos:** `feat`, `fix`, `docs`, `style`, `refactor`, `test`,
`chore`, `perf`, `ci`, `revert`, `wip`, `module`.

**Ejemplos válidos:**

- `feat(evaluador): agrega rubrica para modulo 09`
- `fix(01-python-basico): corrige ejemplo de listas en checks.py`
- `docs(quickstart): aclara setup en Windows`
- `chore(deps): bump pytest a 8.4.0`

## Calidad mínima del cambio

- **Tests:** todo cambio en `scripts/`, `evaluador/` o `tests-infra/` debe
  mantener `python -m pytest tests-infra/` en verde.
- **Validación:** `python scripts/validate_course.py --validate-only` debe
  seguir pasando.
- **Evaluador:** `python -m evaluador` debe reportar 120/120.
- **Lint y formato:** los hooks de `pre-commit` deben pasar (black, flake8,
  isort, bandit, markdownlint, eslint, etc.).
- **Docstrings:** mantén la cobertura de `interrogate` por encima del 85%
  configurado en `pyproject.toml`.

## Reportar problemas

Si encontraste un bug o algo confuso en el material:

1. Revisa los issues existentes para evitar duplicados.
2. Abre un nuevo issue con:
   - Pasos para reproducir el problema.
   - Comportamiento esperado vs. observado.
   - Versión de Python/SO si aplica.
   - Captura o log si ayuda.

## Código de conducta

Este es un proyecto educativo. Sé respetuoso, paciente y constructivo en
toda interacción.

## Licencia

Al contribuir aceptas que tu aporte se publique bajo la misma licencia del
repositorio: [MIT](LICENSE).
