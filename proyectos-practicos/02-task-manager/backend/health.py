# Task Manager Mobile - API Health Check Endpoint
# Provides health status information for monitoring

import os

from flask import Blueprint, jsonify
from models import utcnow

health_bp = Blueprint("health", __name__)


@health_bp.route("/health", methods=["GET"])
def health_check():
    """
    Health check endpoint for monitoring and load balancers

    Returns:
        JSON response with health status and system information
    """
    try:
        # Check database connectivity
        db_status = check_database_health()

        # System information
        health_data = {
            "status": "healthy" if db_status else "degraded",
            "timestamp": utcnow().isoformat(),
            "version": "1.0.0",
            "database": {
                "status": "connected" if db_status else "disconnected",
                "type": "sqlite",
            },
            "environment": os.getenv("FLASK_ENV", "production"),
            "uptime": get_uptime_info(),
        }

        status_code = 200 if db_status else 503

        return jsonify(health_data), status_code

    except Exception as e:
        return (
            jsonify(
                {
                    "status": "unhealthy",
                    "error": str(e),
                    "timestamp": utcnow().isoformat(),
                }
            ),
            500,
        )


def check_database_health():
    """Check database connectivity"""
    try:
        from models import db
        from sqlalchemy import text

        # Simple database query to check connectivity
        db.session.execute(text("SELECT 1"))
        return True
    except Exception:
        return False


def get_uptime_info():
    """Get basic uptime information"""
    try:
        with open("/proc/uptime", "r") as f:
            uptime_seconds = float(f.readline().split()[0])
            return f"{uptime_seconds:.2f} seconds"
    except (OSError, ValueError):
        return "unavailable"


@health_bp.route("/ready", methods=["GET"])
def readiness_check():
    """
    Readiness check for Kubernetes/container orchestration

    Returns:
        JSON response indicating if service is ready to accept traffic
    """
    try:
        # More comprehensive readiness checks
        db_ready = check_database_health()

        # Check if required tables exist
        tables_exist = check_required_tables()

        ready = db_ready and tables_exist

        return (
            jsonify(
                {
                    "ready": ready,
                    "checks": {"database": db_ready, "tables": tables_exist},
                    "timestamp": utcnow().isoformat(),
                }
            ),
            200 if ready else 503,
        )

    except Exception as e:
        return (
            jsonify(
                {"ready": False, "error": str(e), "timestamp": utcnow().isoformat()}
            ),
            500,
        )


def check_required_tables():
    """Check if required database tables exist"""
    try:
        from models import db
        from sqlalchemy import text

        required_tables = ["tasks", "categories"]

        for table in required_tables:
            result = db.session.execute(
                text(
                    "SELECT name FROM sqlite_master"
                    " WHERE type='table' AND name=:table_name"
                ),
                {"table_name": table},
            )
            if not result.fetchone():
                return False

        return True
    except Exception:
        return False


@health_bp.route("/metrics", methods=["GET"])
def metrics():
    """
    Basic metrics endpoint for monitoring

    Returns:
        JSON response with basic application metrics
    """
    try:
        from models import Category, Task, db

        # Get basic counts
        task_count = db.session.query(Task).count()
        category_count = db.session.query(Category).count()

        # Task status breakdown
        task_status_counts = {}
        from models import Status

        for status in Status:
            count = db.session.query(Task).filter(Task.status == status).count()
            task_status_counts[status.value] = count

        # Task priority breakdown
        task_priority_counts = {}
        from models import Priority

        for priority in Priority:
            count = db.session.query(Task).filter(Task.priority == priority).count()
            task_priority_counts[priority.value] = count

        metrics_data = {
            "timestamp": utcnow().isoformat(),
            "counts": {"total_tasks": task_count, "total_categories": category_count},
            "task_status_distribution": task_status_counts,
            "task_priority_distribution": task_priority_counts,
            "database": {"size_mb": get_database_size()},
        }

        return jsonify(metrics_data), 200

    except Exception as e:
        return jsonify({"error": str(e), "timestamp": utcnow().isoformat()}), 500


def get_database_size():
    """Get database file size in MB"""
    try:
        db_path = "task_manager.db"
        if os.path.exists(db_path):
            size_bytes = os.path.getsize(db_path)
            return round(size_bytes / (1024 * 1024), 2)
        return 0
    except OSError:
        return 0
