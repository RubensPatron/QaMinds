module.exports = {
  extends: ['@commitlint/config-conventional'],
  rules: {
    'type-enum': [
      2,
      'always',
      [
        'feat',     // Nueva funcionalidad
        'fix',      // Corrección de errores
        'docs',     // Solo cambios en documentación
        'style',    // Cambios que no afectan el significado del código (espacios, formato, etc.)
        'refactor', // Cambios de código que no corrigen errores ni añaden funcionalidades
        'test',     // Añadir o corregir tests
        'chore',    // Cambios en el proceso de build o herramientas auxiliares
        'perf',     // Cambios que mejoran el rendimiento
        'ci',       // Cambios en la configuración de CI/CD
        'revert',   // Revierte un commit previo
        'wip',      // Work in progress (solo para desarrollo)
        'module',    // Cambios específicos de módulos del curso
      ],
    ],
    'type-case': [2, 'always', 'lower-case'],
    'type-empty': [2, 'never'],
    'subject-empty': [2, 'never'],
    'subject-full-stop': [2, 'never', '.'],
    'subject-case': [
      2,
      'never',
      ['sentence-case', 'start-case', 'pascal-case', 'upper-case'],
    ],
    'header-max-length': [2, 'always', 100],
    'body-leading-blank': [1, 'always'],
    'body-max-line-length': [2, 'always', 120],
    'footer-leading-blank': [1, 'always'],
    'footer-max-line-length': [2, 'always', 120],
  },
};
