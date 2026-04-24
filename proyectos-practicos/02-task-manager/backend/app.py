# Task Manager API - Main Application
# Flask application setup and configuration

import os

from database import create_app, init_database
from flask import jsonify
from flask_cors import CORS
from health import health_bp
from models import db
from routes import api


def create_task_manager_app(config_name="development"):
    """Create and configure the Task Manager Flask application"""

    # Create Flask app with database configuration
    app = create_app(config_name)

    # Configure CORS for mobile app integration
    CORS(
        app,
        resources={
            r"/api/*": {
                "origins": [
                    "http://localhost:*",
                    "http://127.0.0.1:*",
                    "http://10.0.2.2:*",
                ],
                "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
                "allow_headers": ["Content-Type", "Authorization"],
            }
        },
    )

    # Register API blueprint
    app.register_blueprint(api)

    # Register health check blueprint
    app.register_blueprint(health_bp, url_prefix="/api")

    # Root endpoint
    @app.route("/")
    def index():
        """Root endpoint with API information"""
        return jsonify(
            {
                "name": "Task Manager API",
                "version": "1.0.0",
                "description": "REST API for Task Manager Mobile Application",
                "endpoints": {
                    "health": "/api/health",
                    "tasks": "/api/tasks",
                    "categories": "/api/categories",
                    "statistics": "/api/stats",
                },
                "documentation": "See README.md for detailed API documentation",
                "mobile_app_support": True,
                "cors_enabled": True,
            }
        )

    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        return (
            jsonify(
                {
                    "error": "Resource not found",
                    "message": "The requested resource does not exist",
                    "available_endpoints": [
                        "/api/health",
                        "/api/tasks",
                        "/api/categories",
                        "/api/stats",
                    ],
                }
            ),
            404,
        )

    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        return (
            jsonify(
                {
                    "error": "Internal server error",
                    "message": "An unexpected error occurred",
                    "suggestion": "Please try again later or contact support",
                }
            ),
            500,
        )

    @app.errorhandler(400)
    def bad_request(error):
        return (
            jsonify(
                {
                    "error": "Bad request",
                    "message": "The request data is invalid or malformed",
                    "suggestion": "Check your request data and try again",
                }
            ),
            400,
        )

    return app


def initialize_app(app):
    """Initialize the application with database and sample data"""
    print("🚀 Initializing Task Manager API...")

    # Initialize database
    try:
        init_database(app)
        print("✅ Database initialized successfully!")
    except Exception as e:
        print(f"❌ Database initialization failed: {e}")
        raise

    print("🎯 Task Manager API ready to use!")


if __name__ == "__main__":
    # Create the application
    app = create_task_manager_app()

    # Initialize database if it doesn't exist
    db_path = os.path.join(os.path.dirname(__file__), "task_manager.db")
    if not os.path.exists(db_path):
        print("📦 Database not found. Initializing...")
        initialize_app(app)
    else:
        print("📦 Using existing database")

    # Development server configuration
    print("\n" + "=" * 50)
    print("🚀 Starting Task Manager API Server")
    print("=" * 50)
    print("📍 URL: http://localhost:5000")
    print("📍 API Base: http://localhost:5000/api")
    print("📍 Health Check: http://localhost:5000/api/health")
    print("📱 Mobile CORS: Enabled for localhost and emulator")
    print("⚡ Development mode: Auto-reload enabled")
    print("=" * 50)

    # Run the development server
    try:
        app.run(
            host="0.0.0.0",  # Allow connections from mobile emulator
            port=5000,
            debug=True,
            use_reloader=True,
        )
    except KeyboardInterrupt:
        print("\n👋 Task Manager API server stopped by user")
    except Exception as e:
        print(f"\n❌ Server error: {e}")
    finally:
        print("🛑 Task Manager API server shutdown complete")
