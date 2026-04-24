# ===============================================
# Multi-Stage Dockerfile para Calculadora Web
# ===============================================

# ===== STAGE 1: BUILD DEPENDENCIES =====
FROM python:3.9-slim as builder

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Create virtual environment
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# ===== STAGE 2: PRODUCTION IMAGE =====
FROM python:3.9-slim as production

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    FLASK_ENV=production \
    PATH="/opt/venv/bin:$PATH"

# Install runtime dependencies
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/* \
    && apt-get clean

# Copy virtual environment from builder stage
COPY --from=builder /opt/venv /opt/venv

# Create app user for security
RUN groupadd -r appgroup && useradd -r -g appgroup appuser

# Create app directory
WORKDIR /app

# Create necessary directories
RUN mkdir -p logs static/css static/js static/img \
    && chown -R appuser:appgroup /app

# Copy application code
COPY --chown=appuser:appgroup src/ ./src/
COPY --chown=appuser:appgroup features/ ./features/
COPY --chown=appuser:appgroup tests/ ./tests/

# Copy configuration files
COPY --chown=appuser:appgroup .env.example .env

# Set Python path
ENV PYTHONPATH=/app/src

# Switch to non-root user
USER appuser

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:5000/api/health || exit 1

# Expose port
EXPOSE 5000

# Default command
CMD ["python", "src/app.py"]

# ===== STAGE 3: DEVELOPMENT IMAGE =====
FROM production as development

# Switch back to root for development tools
USER root

# Install development dependencies
RUN apt-get update && apt-get install -y \
    git \
    vim \
    htop \
    && rm -rf /var/lib/apt/lists/*

# Install development Python packages
RUN /opt/venv/bin/pip install \
    pytest \
    pytest-cov \
    pytest-html \
    black \
    flake8 \
    isort \
    mypy \
    debugpy

# Copy development configuration
COPY --chown=appuser:appgroup .env.example .env.development

# Set development environment
ENV FLASK_ENV=development \
    FLASK_DEBUG=True

# Switch back to app user
USER appuser

# Development command with auto-reload
CMD ["python", "-m", "flask", "run", "--host=0.0.0.0", "--port=5000", "--reload"]

# ===== STAGE 4: TESTING IMAGE =====
FROM development as testing

USER root

# Install testing dependencies
RUN apt-get update && apt-get install -y \
    chromium-driver \
    chromium \
    && rm -rf /var/lib/apt/lists/*

# Install additional testing tools
RUN /opt/venv/bin/pip install \
    behave \
    selenium \
    requests-mock \
    factory-boy

USER appuser

# Set testing environment
ENV FLASK_ENV=testing \
    TESTING=True

# Command for running tests
CMD ["python", "-m", "pytest", "tests/", "-v", "--cov=src/", "--cov-report=html"]

# ===============================================
# BUILD INSTRUCTIONS
# ===============================================

# Build production image:
# docker build --target production -t calculadora-web:latest .

# Build development image:
# docker build --target development -t calculadora-web:dev .

# Build testing image:
# docker build --target testing -t calculadora-web:test .

# Run production container:
# docker run -p 5000:5000 --env-file .env calculadora-web:latest

# Run development container with volume mounting:
# docker run -p 5000:5000 -v $(pwd):/app --env-file .env.development calculadora-web:dev

# Run tests:
# docker run --rm calculadora-web:test
