# Task Manager API - Utilities
# Helper functions for validation, error handling, and common operations

import re

from flask import jsonify
from models import Category, Priority, Status, db, utcnow  # noqa: F401 (re-exported)


def validate_task_data(data, update=False):  # noqa: C901
    """
    Validate task data for creation or update

    Args:
        data (dict): Task data to validate
        update (bool): Whether this is an update operation

    Returns:
        dict: Validation result with 'valid' and 'errors' keys
    """
    errors = []

    if not data:
        return {"valid": False, "errors": ["No data provided"]}

    # Title validation (required for create, optional for update)
    if not update or "title" in data:
        title = (data.get("title") or "").strip()
        if not title:
            errors.append("Title is required")
        elif len(title) > 100:
            errors.append("Title must be 100 characters or less")
        elif len(title) < 3:
            errors.append("Title must be at least 3 characters long")

    # Description validation (optional)
    if "description" in data:
        description = data.get("description") or ""
        if len(description) > 1000:
            errors.append("Description must be 1000 characters or less")

    # Priority validation (optional, defaults to MEDIUM)
    if "priority" in data:
        priority = data.get("priority")
        if priority:
            try:
                Priority(priority)
            except ValueError:
                errors.append(
                    f"Invalid priority. Must be one of: {[p.value for p in Priority]}"
                )

    # Status validation (optional, defaults to PENDING)
    if "status" in data:
        status = data.get("status")
        if status:
            try:
                Status(status)
            except ValueError:
                errors.append(
                    f"Invalid status. Must be one of: {[s.value for s in Status]}"
                )

    # Category validation (optional)
    if "category_id" in data:
        category_id = data.get("category_id")
        if category_id is not None:
            if not isinstance(category_id, int) or category_id <= 0:
                errors.append("Category ID must be a positive integer")
            else:
                # Check if category exists
                category = db.session.get(Category, category_id)
                if not category:
                    errors.append(f"Category with ID {category_id} does not exist")

    # Due date validation (optional)
    if "due_date" in data:
        due_date = data.get("due_date")
        if due_date:
            # Date format validation is handled in routes.py
            # Here we just check if it's a string
            if not isinstance(due_date, str):
                errors.append("Due date must be a string in YYYY-MM-DD format")
            elif not re.match(r"^\d{4}-\d{2}-\d{2}$", due_date):
                errors.append("Due date must be in YYYY-MM-DD format")

    return {"valid": len(errors) == 0, "errors": errors}


def validate_category_data(data, update=False):
    """
    Validate category data for creation or update

    Args:
        data (dict): Category data to validate
        update (bool): Whether this is an update operation

    Returns:
        dict: Validation result with 'valid' and 'errors' keys
    """
    errors = []

    if not data:
        return {"valid": False, "errors": ["No data provided"]}

    # Name validation (required for create, optional for update)
    if not update or "name" in data:
        name = data.get("name", "").strip()
        if not name:
            errors.append("Category name is required")
        elif len(name) > 50:
            errors.append("Category name must be 50 characters or less")
        elif len(name) < 2:
            errors.append("Category name must be at least 2 characters long")
        elif not re.match(r"^[a-zA-Z0-9\s\-_]+$", name):
            errors.append(
                "Category name can only contain letters, numbers,"
                " spaces, hyphens, and underscores"
            )

    # Description validation (optional)
    if "description" in data:
        description = data.get("description", "")
        if len(description) > 200:
            errors.append("Category description must be 200 characters or less")

    # Color validation (optional)
    if "color" in data:
        color = data.get("color", "").strip()
        if color:
            if not re.match(r"^#[0-9a-fA-F]{6}$", color):
                errors.append("Color must be a valid hex color code (e.g., #007bff)")

    return {"valid": len(errors) == 0, "errors": errors}


def handle_api_error(error, message="An error occurred"):
    """
    Handle API errors consistently

    Args:
        error (Exception): The error that occurred
        message (str): User-friendly error message

    Returns:
        tuple: JSON response and HTTP status code
    """
    error_response = {
        "error": message,
        "details": str(error),
        "type": type(error).__name__,
    }

    # Determine appropriate HTTP status code
    if "not found" in str(error).lower() or "404" in str(error):
        status_code = 404
    elif "duplicate" in str(error).lower() or "already exists" in str(error).lower():
        status_code = 409
    elif "validation" in str(error).lower() or "invalid" in str(error).lower():
        status_code = 400
    else:
        status_code = 500

    return jsonify(error_response), status_code


def format_response(data=None, message="Success", status="success", extra_data=None):
    """
    Format consistent API responses

    Args:
        data: Response data
        message (str): Response message
        status (str): Response status
        extra_data (dict): Additional data to include

    Returns:
        dict: Formatted response
    """
    response = {"status": status, "message": message}

    if data is not None:
        if isinstance(data, list):
            response["data"] = data
            response["count"] = len(data)
        else:
            response["data"] = data

    if extra_data:
        response.update(extra_data)

    return response


def validate_request_json(request):
    """
    Validate that request contains valid JSON

    Args:
        request: Flask request object

    Returns:
        tuple: (is_valid, data_or_error)
    """
    try:
        if not request.is_json:
            return False, "Request must contain JSON data"

        data = request.get_json()
        if data is None:
            return False, "Invalid JSON data"

        return True, data
    except Exception as e:
        return False, f"JSON parsing error: {str(e)}"


def sanitize_string(value, max_length=None):
    """
    Sanitize string input

    Args:
        value: Input value to sanitize
        max_length (int): Maximum allowed length

    Returns:
        str: Sanitized string
    """
    if not isinstance(value, str):
        return str(value) if value is not None else ""

    # Strip whitespace
    sanitized = value.strip()

    # Limit length if specified
    if max_length and len(sanitized) > max_length:
        sanitized = sanitized[:max_length]

    return sanitized


def get_filters_from_request(request):
    """
    Extract and validate filter parameters from request

    Args:
        request: Flask request object

    Returns:
        dict: Validated filters
    """
    filters = {}

    # Category filter
    category_id = request.args.get("category_id", type=int)
    if category_id:
        filters["category_id"] = category_id

    # Priority filter
    priority = request.args.get("priority")
    if priority:
        try:
            Priority(priority)  # Validate
            filters["priority"] = priority
        except ValueError:
            filters["priority_error"] = f"Invalid priority: {priority}"

    # Status filter
    status = request.args.get("status")
    if status:
        try:
            Status(status)  # Validate
            filters["status"] = status
        except ValueError:
            filters["status_error"] = f"Invalid status: {status}"

    # Search filter
    search = request.args.get("search", "").strip()
    if search:
        filters["search"] = sanitize_string(search, max_length=100)

    # Pagination
    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 50, type=int)

    # Validate pagination
    if page < 1:
        page = 1
    if per_page < 1 or per_page > 100:
        per_page = 50

    filters["page"] = page
    filters["per_page"] = per_page

    return filters


def task_matches_filters(task, filters):
    """
    Check if a task matches the given filters

    Args:
        task: Task object
        filters (dict): Filter criteria

    Returns:
        bool: True if task matches all filters
    """
    # Category filter
    if "category_id" in filters:
        if task.category_id != filters["category_id"]:
            return False

    # Priority filter
    if "priority" in filters:
        if task.priority.value != filters["priority"]:
            return False

    # Status filter
    if "status" in filters:
        if task.status.value != filters["status"]:
            return False

    # Search filter
    if "search" in filters:
        search_term = filters["search"].lower()
        if (
            search_term not in task.title.lower()
            and search_term not in (task.description or "").lower()
        ):
            return False

    return True
