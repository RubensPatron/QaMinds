# Task Manager API - Models
# SQLAlchemy models for Task Manager application

from datetime import datetime, timezone
from enum import Enum as PyEnum

from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Enum

db = SQLAlchemy()


def utcnow():
    """Return a naive UTC datetime.

    Replacement for the deprecated ``datetime.utcnow()`` (Python 3.12+).
    Returns a naive datetime in UTC so it stays compatible with the
    existing ``DateTime`` columns (without timezone) used by the models.
    """
    return datetime.now(timezone.utc).replace(tzinfo=None)


class Priority(PyEnum):
    """Task priority levels"""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class Status(PyEnum):
    """Task status options"""

    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"


class Category(db.Model):
    """Task categories model"""

    __tablename__ = "categories"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False, unique=True)
    description = db.Column(db.String(200))
    color = db.Column(db.String(7), default="#007bff")  # Hex color code
    created_at = db.Column(db.DateTime, default=utcnow)

    # Relationships
    tasks = db.relationship(
        "Task", backref="category", lazy=True, cascade="all, delete-orphan"
    )

    def to_dict(self):
        """Convert category to dictionary"""
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "color": self.color,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "task_count": len(self.tasks),
        }

    def __repr__(self):
        return f"<Category {self.name}>"


class Task(db.Model):
    """Tasks model"""

    __tablename__ = "tasks"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    priority = db.Column(Enum(Priority), default=Priority.MEDIUM, nullable=False)
    status = db.Column(Enum(Status), default=Status.PENDING, nullable=False)
    due_date = db.Column(db.Date)
    created_at = db.Column(db.DateTime, default=utcnow)
    updated_at = db.Column(db.DateTime, default=utcnow, onupdate=utcnow)
    completed_at = db.Column(db.DateTime)

    # Foreign Keys
    category_id = db.Column(db.Integer, db.ForeignKey("categories.id"), nullable=True)

    def to_dict(self):
        """Convert task to dictionary"""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "priority": self.priority.value if self.priority else None,
            "status": self.status.value if self.status else None,
            "due_date": self.due_date.isoformat() if self.due_date else None,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "completed_at": (
                self.completed_at.isoformat() if self.completed_at else None
            ),
            "category_id": self.category_id,
            "category_name": self.category.name if self.category else None,
        }

    def mark_completed(self):
        """Mark task as completed"""
        self.status = Status.COMPLETED
        self.completed_at = utcnow()

    def mark_in_progress(self):
        """Mark task as in progress"""
        self.status = Status.IN_PROGRESS
        self.completed_at = None

    def mark_pending(self):
        """Mark task as pending"""
        self.status = Status.PENDING
        self.completed_at = None

    def __repr__(self):
        return f"<Task {self.title} ({self.status.value})>"


class User(db.Model):
    """Basic user model for future authentication"""

    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), nullable=False, unique=True)
    email = db.Column(db.String(120), nullable=False, unique=True)
    created_at = db.Column(db.DateTime, default=utcnow)

    def to_dict(self):
        """Convert user to dictionary"""
        return {
            "id": self.id,
            "username": self.username,
            "email": self.email,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }

    def __repr__(self):
        return f"<User {self.username}>"
