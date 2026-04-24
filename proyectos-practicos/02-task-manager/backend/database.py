# Task Manager API - Database Configuration
# Database setup and configuration utilities

import os

from flask import Flask
from models import Category, Priority, Status, Task, User, db


def create_app(config_name="development"):
    """Create Flask application with database configuration"""
    app = Flask(__name__)

    # Configuration
    if config_name == "testing":
        app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
        app.config["TESTING"] = True
    else:
        # Development/Production database
        db_path = os.path.join(os.path.dirname(__file__), "task_manager.db")
        app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{db_path}"

    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SECRET_KEY"] = os.environ.get(
        "SECRET_KEY", "task-manager-secret-key-2024"
    )

    # Initialize database
    db.init_app(app)

    return app


def init_database(app):
    """Initialize database with tables and sample data"""
    with app.app_context():
        # Drop all tables and recreate
        db.drop_all()
        db.create_all()

        print("✅ Database tables created successfully!")

        # Create default categories
        default_categories = [
            {
                "name": "Personal",
                "description": "Personal tasks and activities",
                "color": "#28a745",
            },
            {
                "name": "Work",
                "description": "Work-related tasks and projects",
                "color": "#007bff",
            },
            {
                "name": "Shopping",
                "description": "Shopping lists and errands",
                "color": "#ffc107",
            },
            {
                "name": "Health",
                "description": "Health and fitness related tasks",
                "color": "#dc3545",
            },
            {
                "name": "Learning",
                "description": "Education and skill development",
                "color": "#6f42c1",
            },
        ]

        # Add categories
        categories = []
        for cat_data in default_categories:
            category = Category(
                name=cat_data["name"],
                description=cat_data["description"],
                color=cat_data["color"],
            )
            db.session.add(category)
            categories.append(category)

        db.session.commit()
        print(f"✅ Created {len(categories)} default categories")

        # Create sample tasks
        sample_tasks = [
            {
                "title": "Complete Python course project",
                "description": (
                    "Finish the Task Manager mobile application"
                    " with all features implemented"
                ),
                "priority": Priority.HIGH,
                "status": Status.IN_PROGRESS,
                "category_id": 5,  # Learning
            },
            {
                "title": "Weekly grocery shopping",
                "description": (
                    "Buy fruits, vegetables, dairy products," " and other essentials"
                ),
                "priority": Priority.MEDIUM,
                "status": Status.PENDING,
                "category_id": 3,  # Shopping
            },
            {
                "title": "Prepare project presentation",
                "description": (
                    "Create slides and demo for the quarterly review meeting"
                ),
                "priority": Priority.HIGH,
                "status": Status.PENDING,
                "category_id": 2,  # Work
            },
            {
                "title": "Morning workout routine",
                "description": "30-minute cardio and strength training session",
                "priority": Priority.MEDIUM,
                "status": Status.COMPLETED,
                "category_id": 4,  # Health
            },
            {
                "title": "Plan weekend trip",
                "description": (
                    "Research destinations, book accommodation," " and plan activities"
                ),
                "priority": Priority.LOW,
                "status": Status.PENDING,
                "category_id": 1,  # Personal
            },
            {
                "title": "Review code changes",
                "description": (
                    "Code review for the new authentication feature implementation"
                ),
                "priority": Priority.MEDIUM,
                "status": Status.PENDING,
                "category_id": 2,  # Work
            },
        ]

        # Add sample tasks
        tasks = []
        for task_data in sample_tasks:
            task = Task(
                title=task_data["title"],
                description=task_data["description"],
                priority=task_data["priority"],
                status=task_data["status"],
                category_id=task_data["category_id"],
            )
            if task_data["status"] == Status.COMPLETED:
                task.mark_completed()
            db.session.add(task)
            tasks.append(task)

        db.session.commit()
        print(f"✅ Created {len(tasks)} sample tasks")

        # Create sample user
        user = User(username="demo_user", email="demo@taskmanager.com")
        db.session.add(user)
        db.session.commit()
        print("✅ Created demo user")

        print("\n🎯 Database initialization completed successfully!")
        print("📊 Summary:")
        print(f"   - Categories: {Category.query.count()}")
        print(f"   - Tasks: {Task.query.count()}")
        print(f"   - Users: {User.query.count()}")


def get_database_stats():
    """Get database statistics"""
    try:
        return {
            "categories": Category.query.count(),
            "tasks": Task.query.count(),
            "users": User.query.count(),
            "completed_tasks": Task.query.filter_by(status=Status.COMPLETED).count(),
            "pending_tasks": Task.query.filter_by(status=Status.PENDING).count(),
            "in_progress_tasks": Task.query.filter_by(
                status=Status.IN_PROGRESS
            ).count(),
        }
    except Exception as e:
        return {"error": str(e)}


if __name__ == "__main__":
    # Initialize database when run directly
    app = create_app()
    init_database(app)
