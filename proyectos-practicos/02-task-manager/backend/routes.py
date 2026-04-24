# Task Manager API - Routes
# REST API endpoints for tasks and categories management

from datetime import datetime

from flask import Blueprint, jsonify, request
from models import Category, Priority, Status, Task, db, utcnow
from utils import handle_api_error, validate_category_data, validate_task_data

# Create blueprints
api = Blueprint("api", __name__, url_prefix="/api")


# ================================
# Health Check Endpoints
# ================================


@api.route("/health", methods=["GET"])
def health_check():
    """API health check endpoint"""
    from database import get_database_stats

    try:
        stats = get_database_stats()
        return (
            jsonify(
                {
                    "status": "healthy",
                    "message": "Task Manager API is running",
                    "timestamp": utcnow().isoformat(),
                    "database_stats": stats,
                }
            ),
            200,
        )
    except Exception as e:
        return handle_api_error(e, "Health check failed")


# ================================
# Task Endpoints
# ================================


@api.route("/tasks", methods=["GET"])
def get_tasks():
    """Get all tasks with optional filtering"""
    try:
        # Query parameters for filtering
        category_id = request.args.get("category_id", type=int)
        priority = request.args.get("priority")
        status = request.args.get("status")
        search = request.args.get("search", "").strip()

        # Build query
        query = Task.query

        # Apply filters
        if category_id:
            query = query.filter(Task.category_id == category_id)

        if priority:
            try:
                priority_enum = Priority(priority)
                query = query.filter(Task.priority == priority_enum)
            except ValueError:
                return (
                    jsonify(
                        {
                            "error": "Invalid priority value",
                            "valid_priorities": [p.value for p in Priority],
                        }
                    ),
                    400,
                )

        if status:
            try:
                status_enum = Status(status)
                query = query.filter(Task.status == status_enum)
            except ValueError:
                return (
                    jsonify(
                        {
                            "error": "Invalid status value",
                            "valid_statuses": [s.value for s in Status],
                        }
                    ),
                    400,
                )

        if search:
            query = query.filter(
                db.or_(Task.title.contains(search), Task.description.contains(search))
            )

        # Order by priority and creation date
        tasks = query.order_by(Task.priority.desc(), Task.created_at.desc()).all()

        return (
            jsonify(
                {
                    "tasks": [task.to_dict() for task in tasks],
                    "count": len(tasks),
                    "filters_applied": {
                        "category_id": category_id,
                        "priority": priority,
                        "status": status,
                        "search": search if search else None,
                    },
                }
            ),
            200,
        )

    except Exception as e:
        return handle_api_error(e, "Failed to retrieve tasks")


@api.route("/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    """Get a specific task by ID"""
    try:
        task = db.get_or_404(Task, task_id)
        return jsonify(task.to_dict()), 200
    except Exception as e:
        return handle_api_error(e, f"Failed to retrieve task {task_id}")


@api.route("/tasks", methods=["POST"])
def create_task():
    """Create a new task"""
    try:
        data = request.get_json(silent=True)
        if data is None:
            return (
                jsonify(
                    {
                        "error": "Invalid or missing JSON body",
                        "expected": "application/json with a valid JSON object",
                    }
                ),
                400,
            )

        # Validate input data
        validation_result = validate_task_data(data)
        if not validation_result["valid"]:
            return (
                jsonify(
                    {
                        "error": "Invalid task data",
                        "details": validation_result["errors"],
                    }
                ),
                400,
            )

        # Create new task
        task = Task(
            title=data["title"],
            description=data.get("description", ""),
            priority=Priority(data.get("priority", Priority.MEDIUM.value)),
            status=Status(data.get("status", Status.PENDING.value)),
            category_id=data.get("category_id"),
        )

        # Handle due_date if provided
        if data.get("due_date"):
            try:
                task.due_date = datetime.strptime(data["due_date"], "%Y-%m-%d").date()
            except ValueError:
                return (
                    jsonify(
                        {
                            "error": "Invalid due_date format",
                            "expected_format": "YYYY-MM-DD",
                        }
                    ),
                    400,
                )

        db.session.add(task)
        db.session.commit()

        return (
            jsonify({"message": "Task created successfully", "task": task.to_dict()}),
            201,
        )

    except Exception as e:
        db.session.rollback()
        return handle_api_error(e, "Failed to create task")


@api.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):  # noqa: C901
    """Update an existing task"""
    try:
        task = db.get_or_404(Task, task_id)
        data = request.get_json(silent=True)
        if data is None:
            return (
                jsonify(
                    {
                        "error": "Invalid or missing JSON body",
                        "expected": "application/json with a valid JSON object",
                    }
                ),
                400,
            )

        # Validate input data
        validation_result = validate_task_data(data, update=True)
        if not validation_result["valid"]:
            return (
                jsonify(
                    {
                        "error": "Invalid task data",
                        "details": validation_result["errors"],
                    }
                ),
                400,
            )

        # Update task fields
        if "title" in data:
            task.title = data["title"]
        if "description" in data:
            task.description = data["description"]
        if "priority" in data:
            task.priority = Priority(data["priority"])
        if "status" in data:
            new_status = Status(data["status"])
            if new_status != task.status:
                task.status = new_status
                if new_status == Status.COMPLETED:
                    task.mark_completed()
                else:
                    task.completed_at = None
        if "category_id" in data:
            task.category_id = data["category_id"]
        if "due_date" in data:
            if data["due_date"]:
                try:
                    task.due_date = datetime.strptime(
                        data["due_date"], "%Y-%m-%d"
                    ).date()
                except ValueError:
                    return (
                        jsonify(
                            {
                                "error": "Invalid due_date format",
                                "expected_format": "YYYY-MM-DD",
                            }
                        ),
                        400,
                    )
            else:
                task.due_date = None

        task.updated_at = utcnow()
        db.session.commit()

        return (
            jsonify({"message": "Task updated successfully", "task": task.to_dict()}),
            200,
        )

    except Exception as e:
        db.session.rollback()
        return handle_api_error(e, f"Failed to update task {task_id}")


@api.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    """Delete a task"""
    try:
        task = db.get_or_404(Task, task_id)
        task_dict = task.to_dict()  # Save for response

        db.session.delete(task)
        db.session.commit()

        return (
            jsonify(
                {"message": "Task deleted successfully", "deleted_task": task_dict}
            ),
            200,
        )

    except Exception as e:
        db.session.rollback()
        return handle_api_error(e, f"Failed to delete task {task_id}")


# ================================
# Task Status Management
# ================================


@api.route("/tasks/<int:task_id>/complete", methods=["POST"])
def complete_task(task_id):
    """Mark a task as completed"""
    try:
        task = db.get_or_404(Task, task_id)
        task.mark_completed()
        db.session.commit()

        return (
            jsonify({"message": "Task marked as completed", "task": task.to_dict()}),
            200,
        )

    except Exception as e:
        db.session.rollback()
        return handle_api_error(e, f"Failed to complete task {task_id}")


@api.route("/tasks/<int:task_id>/start", methods=["POST"])
def start_task(task_id):
    """Mark a task as in progress"""
    try:
        task = db.get_or_404(Task, task_id)
        task.mark_in_progress()
        db.session.commit()

        return (
            jsonify({"message": "Task marked as in progress", "task": task.to_dict()}),
            200,
        )

    except Exception as e:
        db.session.rollback()
        return handle_api_error(e, f"Failed to start task {task_id}")


# ================================
# Category Endpoints
# ================================


@api.route("/categories", methods=["GET"])
def get_categories():
    """Get all categories"""
    try:
        categories = Category.query.order_by(Category.name).all()
        return (
            jsonify(
                {
                    "categories": [category.to_dict() for category in categories],
                    "count": len(categories),
                }
            ),
            200,
        )
    except Exception as e:
        return handle_api_error(e, "Failed to retrieve categories")


@api.route("/categories/<int:category_id>", methods=["GET"])
def get_category(category_id):
    """Get a specific category by ID"""
    try:
        category = db.get_or_404(Category, category_id)
        return jsonify(category.to_dict()), 200
    except Exception as e:
        return handle_api_error(e, f"Failed to retrieve category {category_id}")


@api.route("/categories", methods=["POST"])
def create_category():
    """Create a new category"""
    try:
        data = request.get_json(silent=True)
        if data is None:
            return (
                jsonify(
                    {
                        "error": "Invalid or missing JSON body",
                        "expected": "application/json with a valid JSON object",
                    }
                ),
                400,
            )

        # Validate input data
        validation_result = validate_category_data(data)
        if not validation_result["valid"]:
            return (
                jsonify(
                    {
                        "error": "Invalid category data",
                        "details": validation_result["errors"],
                    }
                ),
                400,
            )

        # Check if category name already exists
        existing_category = Category.query.filter_by(name=data["name"]).first()
        if existing_category:
            return (
                jsonify(
                    {
                        "error": "Category name already exists",
                        "existing_category_id": existing_category.id,
                    }
                ),
                409,
            )

        # Create new category
        category = Category(
            name=data["name"],
            description=data.get("description", ""),
            color=data.get("color", "#007bff"),
        )

        db.session.add(category)
        db.session.commit()

        return (
            jsonify(
                {
                    "message": "Category created successfully",
                    "category": category.to_dict(),
                }
            ),
            201,
        )

    except Exception as e:
        db.session.rollback()
        return handle_api_error(e, "Failed to create category")


@api.route("/categories/<int:category_id>", methods=["PUT"])
def update_category(category_id):
    """Update an existing category"""
    try:
        category = db.get_or_404(Category, category_id)
        data = request.get_json(silent=True)
        if data is None:
            return (
                jsonify(
                    {
                        "error": "Invalid or missing JSON body",
                        "expected": "application/json with a valid JSON object",
                    }
                ),
                400,
            )

        # Validate input data
        validation_result = validate_category_data(data, update=True)
        if not validation_result["valid"]:
            return (
                jsonify(
                    {
                        "error": "Invalid category data",
                        "details": validation_result["errors"],
                    }
                ),
                400,
            )

        # Check if new name conflicts with existing categories
        if "name" in data and data["name"] != category.name:
            existing_category = Category.query.filter_by(name=data["name"]).first()
            if existing_category:
                return (
                    jsonify(
                        {
                            "error": "Category name already exists",
                            "existing_category_id": existing_category.id,
                        }
                    ),
                    409,
                )

        # Update category fields
        if "name" in data:
            category.name = data["name"]
        if "description" in data:
            category.description = data["description"]
        if "color" in data:
            category.color = data["color"]

        db.session.commit()

        return (
            jsonify(
                {
                    "message": "Category updated successfully",
                    "category": category.to_dict(),
                }
            ),
            200,
        )

    except Exception as e:
        db.session.rollback()
        return handle_api_error(e, f"Failed to update category {category_id}")


@api.route("/categories/<int:category_id>", methods=["DELETE"])
def delete_category(category_id):
    """Delete a category"""
    try:
        category = db.get_or_404(Category, category_id)
        force = request.args.get("force", "false").lower() == "true"

        # Check if category has tasks and force flag is not set
        if category.tasks and not force:
            return (
                jsonify(
                    {
                        "error": "Cannot delete category with existing tasks",
                        "task_count": len(category.tasks),
                        "suggestion": "Move or delete tasks first, or use force=true",
                    }
                ),
                409,
            )

        # When force=true, cascade delete removes associated tasks thanks
        # to the relationship configuration on the Category model.
        category_dict = category.to_dict()  # Save for response
        db.session.delete(category)
        db.session.commit()

        return (
            jsonify(
                {
                    "message": "Category deleted successfully",
                    "deleted_category": category_dict,
                    "force_delete": force,
                }
            ),
            200,
        )

    except Exception as e:
        db.session.rollback()
        return handle_api_error(e, f"Failed to delete category {category_id}")


# ================================
# Statistics Endpoints
# ================================


@api.route("/stats", methods=["GET"])
def get_stats():
    """Get task and category statistics"""
    try:
        from database import get_database_stats

        stats = get_database_stats()

        # Additional statistics
        priority_stats = (
            db.session.query(Task.priority, db.func.count(Task.id))
            .group_by(Task.priority)
            .all()
        )

        category_stats = (
            db.session.query(Category.name, db.func.count(Task.id))
            .outerjoin(Task)
            .group_by(Category.id, Category.name)
            .all()
        )

        return (
            jsonify(
                {
                    "general_stats": stats,
                    "priority_distribution": {
                        priority.value: count for priority, count in priority_stats
                    },
                    "category_distribution": {
                        name: count for name, count in category_stats
                    },
                    "generated_at": utcnow().isoformat(),
                }
            ),
            200,
        )

    except Exception as e:
        return handle_api_error(e, "Failed to generate statistics")
