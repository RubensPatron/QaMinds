# Calculadora BDD — solución de referencia (Módulo 04)

Ejemplo completo y ejecutable de BDD con Behave: Gherkin en español,
environment, steps y lógica de dominio.

## Estructura

```text
calculadora_bdd/
├── calculadora.py            ← lógica (sin tests)
└── features/
    ├── calculadora.feature   ← escenarios en Gherkin-es
    ├── environment.py        ← hooks + sys.path
    └── steps/
        └── calculadora_steps.py
```

## Ejecutar

```bash
cd 04-behave-bdd/soluciones/calculadora_bdd
behave                         # corre todos los escenarios
behave --tags=~@wip            # excluye los marcados @wip
behave --format=json.pretty -o behave-results.json   # reporte JSON
```

Salida esperada: 4 escenarios (incluyendo los 3 del Scenario Outline),
13 steps, 0 fallos.

## Puntos didácticos

1. **`# language: es`** permite `Característica`, `Escenario`, `Dado`,
   `Cuando`, `Entonces` en español.
2. **`Antecedentes:`** (Background) elimina duplicación de steps entre
   escenarios.
3. **`Esquema del escenario:` + `Ejemplos:`** = table-driven BDD.
4. **Excepciones se capturan en el When**, se asertean en el Then —
   nunca dejas que una excepción rompa el runner.
5. **`sys.path` en `environment.py`** evita tener que instalar el
   paquete para correr los features.
