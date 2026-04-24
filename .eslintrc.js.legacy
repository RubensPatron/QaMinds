module.exports = {
  env: {
    browser: true,
    es2021: true,
    node: true,
  },
  extends: [
    'eslint:recommended',
  ],
  parserOptions: {
    ecmaVersion: 12,
    sourceType: 'module',
  },
  rules: {
    // Errores
    // console.log es warning; console.warn / console.error son OK
    // en catch blocks (practica estandar en apps web).
    'no-console': ['warn', { allow: ['warn', 'error'] }],
    'no-unused-vars': 'error',
    'no-undef': 'error',
    'no-unreachable': 'error',
    'no-duplicate-case': 'error',

    // Buenas prácticas
    'eqeqeq': 'error',
    'no-eval': 'error',
    'no-implied-eval': 'error',
    'no-new-func': 'error',
    'no-script-url': 'error',

    // Estilo (warnings para no bloquear CI)
    'indent': ['warn', 2],
    'quotes': ['warn', 'single'],
    'semi': ['warn', 'always'],
    'comma-dangle': ['warn', 'always-multiline'],
    'no-trailing-spaces': 'warn',
    'eol-last': 'warn',

    // Variables
    'no-var': 'error',
    'prefer-const': 'error',
    'prefer-arrow-callback': 'warn',

    // Específico para calculadora web
    'no-global-assign': 'error',
    'no-implicit-globals': 'error',
  },
  globals: {
    // Para la calculadora web (browser globals)
    'document': 'readonly',
    'window': 'readonly',
    'console': 'readonly',
    'fetch': 'readonly',
    'alert': 'readonly',
    'confirm': 'readonly',

    // Bootstrap (si se usa)
    'bootstrap': 'readonly',
    'Bootstrap': 'readonly',
  },
  ignorePatterns: [
    'node_modules/',
    'venv/',
    '.git/',
    'dist/',
    'build/',
    '**/htmlcov/**',
    '*.min.js',
  ],
};
