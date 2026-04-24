#!/bin/bash
# Task Manager - Docker Entrypoint Script
# Initialize container and start application

set -e

echo "🚀 Starting Task Manager API Container"
echo "======================================"

# Check if database exists
DB_PATH="/app/backend/task_manager.db"

if [ ! -f "$DB_PATH" ]; then
    echo "📦 Database not found. Initializing..."
    cd /app/backend && python init_db.py
    echo "✅ Database initialized"
else
    echo "📦 Using existing database"
fi

# Set proper permissions
echo "🔧 Setting permissions..."
chown -R app:app /app/data /app/logs 2>/dev/null || true

# Print environment info
echo "🌍 Environment: ${FLASK_ENV:-production}"
echo "🐍 Python version: $(python --version)"
echo "📍 Working directory: $(pwd)"
echo "🔗 API will be available at: http://localhost:5000"

echo "======================================"
echo "🎯 Starting Task Manager API..."
echo "======================================"

# Execute the main command
exec "$@"
