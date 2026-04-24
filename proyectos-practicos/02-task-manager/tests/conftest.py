# Task Manager API - Test Configuration
# pytest configuration and fixtures for API testing

import sys
from pathlib import Path

import pytest

# Add backend directory to Python path
backend_dir = Path(__file__).parent.parent / "backend"
sys.path.insert(0, str(backend_dir))

# Add project root so that ``mobile`` (parte mobile del proyecto) sea
# importable como paquete top-level desde los tests de tests/mobile/.
project_root = Path(__file__).parent.parent
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

from app import create_task_manager_app  # noqa: E402
from models import Category, Priority, Status, Task, db  # noqa: E402,F401


@pytest.fixture(scope="function")
def app():
    """Create Flask app for testing with an isolated in-memory database."""
    app = create_task_manager_app(config_name="testing")
    app.config["TESTING"] = True
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
    app.config["WTF_CSRF_ENABLED"] = False

    with app.app_context():
        # Ensure a completely clean schema per test to avoid leaking
        # state between tests that share the global SQLAlchemy instance.
        db.drop_all()
        db.create_all()
        try:
            yield app
        finally:
            db.session.remove()
            db.drop_all()


@pytest.fixture(scope="function")
def client(app):
    """Create test client"""
    return app.test_client()


@pytest.fixture(scope="function")
def runner(app):
    """Create test runner"""
    return app.test_cli_runner()


@pytest.fixture(scope="function")
def db_with_data(app):
    """Database with sample test data"""
    with app.app_context():
        # Create test categories
        work_cat = Category(name="Work", description="Work tasks", color="#007bff")
        personal_cat = Category(
            name="Personal", description="Personal tasks", color="#28a745"
        )

        db.session.add(work_cat)
        db.session.add(personal_cat)
        db.session.commit()

        # Create test tasks
        task1 = Task(
            title="Complete project",
            description="Finish the task manager project",
            priority=Priority.HIGH,
            status=Status.IN_PROGRESS,
            category_id=work_cat.id,
        )

        task2 = Task(
            title="Buy groceries",
            description="Weekly shopping",
            priority=Priority.MEDIUM,
            status=Status.PENDING,
            category_id=personal_cat.id,
        )

        task3 = Task(
            title="Exercise",
            description="Morning workout",
            priority=Priority.LOW,
            status=Status.COMPLETED,
            category_id=personal_cat.id,
        )
        task3.mark_completed()

        db.session.add(task1)
        db.session.add(task2)
        db.session.add(task3)
        db.session.commit()

        yield db


@pytest.fixture
def sample_task_data():
    """Sample task data for testing"""
    return {
        "title": "Test Task",
        "description": "This is a test task",
        "priority": "medium",
        "status": "pending",
        "due_date": "2024-12-31",
    }


@pytest.fixture
def sample_category_data():
    """Sample category data for testing"""
    return {
        "name": "Test Category",
        "description": "This is a test category",
        "color": "#ff5733",
    }


@pytest.fixture
def api_headers():
    """Common API headers for testing"""
    return {"Content-Type": "application/json", "Accept": "application/json"}
