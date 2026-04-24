<!--
  Plantilla de Merge Request por defecto.
  Rellena cada sección; el/los reviewers se auto-asignan vía CODEOWNERS.
-->

## 🎯 Qué cambia

<!-- Resumen en 1-3 oraciones de QUÉ y POR QUÉ. -->

## 🔗 Alcance

<!-- Marca con "x" lo aplicable. -->

- [ ] Módulo afectado: `XX-<nombre>` (o N/A si es cross-cutting)
- [ ] `evaluador/` (criterios, checks, salida)
- [ ] CI/CD (`.gitlab-ci.yml`, pipelines de proyectos)
- [ ] Documentación (README, guías, NAVEGACION, INDICE_DOCUMENTACION)
- [ ] Tooling (pre-commit, linters, requirements)
- [ ] Otro: ___

## ✅ Checklist

- [ ] El título sigue [Conventional Commits](https://www.conventionalcommits.org/)
      (ej. `feat(evaluador): ...`, `fix(ci): ...`, `docs(rubrica): ...`).
- [ ] Pre-commit pasa localmente (`pre-commit run --all-files`).
- [ ] `python validate_course.py --validate-only` pasa.
- [ ] `python -m evaluador` sigue en 100% (o explico la variación abajo).
- [ ] Tests del módulo/proyecto tocado pasan (pytest/behave según aplique).
- [ ] No agrego dependencias nuevas sin justificarlas en la descripción.
- [ ] No rompo ejemplos didácticos de módulos anteriores.

## 🧪 Cómo probar

```bash
# Pega aquí los comandos exactos que el reviewer debería correr.
```

## 📚 Impacto pedagógico

<!--
  Responde solo si tocas contenido del curso:
  - ¿Cambia el contrato de algún ejercicio?
  - ¿Cambia la rúbrica o el puntaje?
  - ¿Afecta a estudiantes con ramas viejas?
-->

## 🔗 Issues relacionados

<!-- Closes #123, Refs #456 -->

/label ~review-needed
