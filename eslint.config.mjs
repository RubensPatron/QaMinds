// ESLint flat config (ESLint v9+) - reemplaza al legacy .eslintrc.js.
//
// La razon de migrar:
// - ESLint v9.0 (abril 2024) marco eslintrc como deprecated y v10
//   lo eliminara. La flat config es ahora el formato oficial.
// - El nuevo formato es mas explicito: cada bloque expone files,
//   languageOptions y rules; nada se "extiende" magicamente desde
//   strings. Eso facilita debuggear "por que esta regla aplica".
// - Se puede componer con archivos .mjs/.cjs sin trucos de require.
//
// Doc oficial:
//   https://eslint.org/docs/latest/use/configure/configuration-files
//
// Si algun alumno tiene Node muy viejo, el equivalente legacy quedo
// disponible en .eslintrc.js.legacy para consulta historica.

import js from '@eslint/js';
import globals from 'globals';

export default [
  // 1) Patrones a ignorar (reemplaza ignorePatterns del legacy).
  //    En flat config, un objeto SOLO con `ignores` aplica
  //    globalmente al run, no por archivo.
  {
    ignores: [
      '**/node_modules/**',
      '**/venv/**',
      '**/.git/**',
      '**/dist/**',
      '**/build/**',
      '**/htmlcov/**',
      '**/__pycache__/**',
      '**/*.min.js',
      // El config legacy queda como referencia historica.
      '.eslintrc.js.legacy',
    ],
  },

  // 2) Recommended rules de ESLint para todos los .js. Esto reemplaza
  //    `extends: ['eslint:recommended']` del eslintrc.
  {
    files: ['**/*.js', '**/*.mjs', '**/*.cjs'],
    ...js.configs.recommended,
  },

  // 3) Configuracion principal del proyecto: globals, parser y
  //    reglas custom. Es el bloque que el alumno mas modificara.
  {
    files: ['**/*.js'],
    languageOptions: {
      ecmaVersion: 2022,
      sourceType: 'module',
      globals: {
        // Browser para la calculadora web (DOM, fetch, etc.).
        ...globals.browser,
        // Node para los .js de tooling (commitlint config, etc.).
        ...globals.node,
        // Bootstrap se carga via CDN como global; lo declaramos
        // readonly para que `bootstrap.Modal` no dispare no-undef.
        bootstrap: 'readonly',
        Bootstrap: 'readonly',
      },
    },
    rules: {
      // === Errores ===
      // console.log es warning; warn/error siempre permitidos
      // (practica estandar dentro de catch blocks).
      'no-console': ['warn', { allow: ['warn', 'error'] }],
      'no-unused-vars': [
        'error',
        {
          // Permite ``catch (error)`` aunque no se use: es practica
          // valida cuando se quiere fallar silencioso (la fecha es
          // un ejemplo: si parsing falla, devolvemos un placeholder).
          // Tambien tolera variables prefijadas con _ (convencion
          // explicita de "intencionalmente no usado").
          caughtErrors: 'none',
          argsIgnorePattern: '^_',
          varsIgnorePattern: '^_',
        },
      ],
      'no-undef': 'error',
      'no-unreachable': 'error',
      'no-duplicate-case': 'error',

      // === Buenas practicas ===
      eqeqeq: 'error',
      'no-eval': 'error',
      'no-implied-eval': 'error',
      'no-new-func': 'error',
      'no-script-url': 'error',

      // === Estilo (warnings para no bloquear CI) ===
      indent: ['warn', 2],
      quotes: ['warn', 'single'],
      semi: ['warn', 'always'],
      'comma-dangle': ['warn', 'always-multiline'],
      'no-trailing-spaces': 'warn',
      'eol-last': 'warn',

      // === Variables ===
      'no-var': 'error',
      'prefer-const': 'error',
      'prefer-arrow-callback': 'warn',

      // === Especifico para calculadora web ===
      'no-global-assign': 'error',
      'no-implicit-globals': 'error',
    },
  },

  // 4) Override para archivos de tooling Node (configs raiz como
  //    .commitlintrc.js / .eslintrc.js.legacy si alguien lo edita).
  //    Permitimos `module.exports` y otros patrones CJS sin warnings.
  {
    files: ['.commitlintrc.js', '*.config.js', '*.config.cjs'],
    languageOptions: {
      sourceType: 'commonjs',
      globals: globals.node,
    },
  },
];
