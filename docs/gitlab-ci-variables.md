# ===============================================

# Variables de Entorno para GitLab CI/CD

# ===============================================

# Configura estas variables en GitLab -> Settings -> CI/CD -> Variables

# ===== OBLIGATORIAS =====

# Docker Registry (para build:docker)

CI_REGISTRY=registry.gitlab.com  # URL del registry
CI_REGISTRY_USER=gitlab-ci-token  # Usuario del registry
CI_REGISTRY_PASSWORD=${CI_JOB_TOKEN}  # Token automático de GitLab

# ===== OPCIONALES PERO RECOMENDADAS =====

# Notificaciones (para notify jobs)

WEBHOOK_URL=https://hooks.slack.com/services/YOUR/SLACK/WEBHOOK

# O para Discord

# WEBHOOK_URL=https://discord.com/api/webhooks/YOUR/DISCORD/WEBHOOK

# O para Teams

# WEBHOOK_URL=https://outlook.office.com/webhook/YOUR/TEAMS/WEBHOOK

# ===== CONFIGURACIÓN EN GITLAB =====

# 1. Ve a tu proyecto en GitLab

# 2. Settings -> CI/CD -> Variables

# 3. Agrega cada variable con estos valores

# WEBHOOK_URL (opcional)

# - Type: Variable

# - Environment scope: All environments  

# - Protected: No (a menos que solo quieras en branches protegidas)

# - Masked: Sí (para ocultar en logs)

# - Value: Tu URL de webhook real

# CI_REGISTRY_IMAGE (automática)

# - GitLab la crea automáticamente

# - Formato: registry.gitlab.com/usuario/proyecto

# ===== VARIABLES AUTOMÁTICAS DE GITLAB =====

# Estas las proporciona GitLab automáticamente

# CI_COMMIT_SHA - Hash del commit

# CI_COMMIT_BRANCH - Nombre de la rama

# CI_COMMIT_AUTHOR - Autor del commit

# CI_COMMIT_MESSAGE - Mensaje del commit

# CI_PIPELINE_URL - URL del pipeline

# CI_PIPELINE_DURATION - Duración del pipeline

# CI_JOB_NAME - Nombre del job actual

# CI_JOB_TOKEN - Token temporal para API

# CI_DEFAULT_BRANCH - Rama principal (main/master)

# CI_MERGE_REQUEST_* - Variables de merge request

# ===== CONFIGURACIÓN AVANZADA (OPCIONAL) =====

# Para environments personalizados

# STAGING_URL=https://staging.tu-dominio.com

# PRODUCTION_URL=https://tu-dominio.com

# Para integraciones externas

# SONAR_TOKEN=tu-token-de-sonarqube

# CODECOV_TOKEN=tu-token-de-codecov

# ===== EJEMPLO DE CONFIGURACIÓN MÍNIMA =====

# Para usar el pipeline básico, solo necesitas

# 1. Habilitar GitLab Container Registry (gratis)

# 2. Opcionalmente configurar WEBHOOK_URL para notificaciones

# 3. Todo lo demás funciona automáticamente

# ===== TROUBLESHOOTING =====

# Si el build de Docker falla

# - Verifica que GitLab Container Registry esté habilitado

# - En Settings -> General -> Visibility -> Container Registry: Enabled

# Si las notificaciones no funcionan

# - Verifica que WEBHOOK_URL esté configurada correctamente

# - Los jobs notify:* fallarán silenciosamente si no está configurada

# Si los deployment manuales no aparecen

# - Ve a Deployments -> Environments en GitLab

# - Los environments se crean automáticamente en el primer deploy
