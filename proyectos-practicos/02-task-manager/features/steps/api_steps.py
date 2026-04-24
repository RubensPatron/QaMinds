# Task Manager API - BDD Step Definitions for API Testing
# Step implementations for Behave BDD scenarios

import sys
from pathlib import Path

import requests
from behave import given, then, when

# Add backend to path for imports
backend_dir = Path(__file__).parent.parent.parent / "backend"
sys.path.insert(0, str(backend_dir))

from models import Priority, Status  # noqa: E402,F401

# Configuration
API_BASE_URL = "http://localhost:5000/api"


class APITestContext:
    """Context class to store test data between steps"""

    def __init__(self):
        self.response = None
        self.last_task_id = None
        self.last_category_id = None
        self.created_tasks = []
        self.created_categories = []
        self.test_data = {}


def before_scenario(context, scenario):
    """Initialize context before each scenario"""
    if not hasattr(context, "api"):
        context.api = APITestContext()


# ===============================
# Background & Setup Steps
# ===============================


@given("the Task Manager API is running")
def step_api_is_running(context):
    """Verify API is accessible"""
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=5)
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        print("✅ API is running and healthy")
    except Exception as e:
        raise AssertionError(f"API is not running: {e}")


@given("the database is clean")
def step_database_is_clean(context):
    """Clean database by deleting all tasks and categories"""
    # Delete all tasks first
    try:
        response = requests.get(f"{API_BASE_URL}/tasks")
        if response.status_code == 200:
            tasks = response.json()["tasks"]
            for task in tasks:
                requests.delete(f"{API_BASE_URL}/tasks/{task['id']}")

        # Delete all categories
        response = requests.get(f"{API_BASE_URL}/categories")
        if response.status_code == 200:
            categories = response.json()["categories"]
            for category in categories:
                requests.delete(
                    f"{API_BASE_URL}/categories/{category['id']}?force=true"
                )

        print("✅ Database cleaned")
    except Exception as e:
        print(f"⚠️  Database cleaning failed: {e}")


@given("I have the following categories")
def step_create_categories(context):
    """Create categories from table data"""
    context.api.created_categories = []

    for row in context.table:
        category_data = {
            "name": row["name"],
            "description": row["description"],
            "color": row["color"],
        }

        response = requests.post(
            f"{API_BASE_URL}/categories",
            json=category_data,
            headers={"Content-Type": "application/json"},
        )

        assert (
            response.status_code == 201
        ), f"Failed to create category: {response.text}"

        category = response.json()["category"]
        context.api.created_categories.append(category)
        context.api.test_data[row["name"]] = category["id"]

        print(f"✅ Created category: {category['name']} (ID: {category['id']})")


@given("I have the following tasks")
def step_create_tasks(context):
    """Create tasks from table data"""
    context.api.created_tasks = []

    for row in context.table:
        task_data = {
            "title": row["title"],
            "priority": row["priority"],
            "status": row["status"],
        }

        if "category_id" in row.headings:
            task_data["category_id"] = int(row["category_id"])

        if "description" in row.headings:
            task_data["description"] = row["description"]

        response = requests.post(
            f"{API_BASE_URL}/tasks",
            json=task_data,
            headers={"Content-Type": "application/json"},
        )

        assert response.status_code == 201, f"Failed to create task: {response.text}"

        task = response.json()["task"]
        context.api.created_tasks.append(task)

        print(f"✅ Created task: {task['title']} (ID: {task['id']})")


# ===============================
# Task Steps
# ===============================


@when("I create a task with the following data")
def step_create_task(context):
    """Create a task with data from table"""
    task_data = {}

    for row in context.table:
        field = row["field"]
        value = row["value"]

        # Convert values to appropriate types
        if field == "category_id":
            task_data[field] = int(value)
        else:
            task_data[field] = value

    context.api.response = requests.post(
        f"{API_BASE_URL}/tasks",
        json=task_data,
        headers={"Content-Type": "application/json"},
    )

    if context.api.response.status_code == 201:
        task = context.api.response.json()["task"]
        context.api.last_task_id = task["id"]
        print(f"✅ Task creation attempted: {task['title']} (ID: {task['id']})")
    else:
        print(f"❌ Task creation failed: {context.api.response.text}")


@when("I request all tasks")
def step_get_all_tasks(context):
    """Request all tasks from API"""
    context.api.response = requests.get(f"{API_BASE_URL}/tasks")
    print("✅ Requested all tasks")


@when("I request the task by ID")
def step_get_task_by_id(context):
    """Request specific task by ID"""
    task_id = context.api.last_task_id or context.api.created_tasks[0]["id"]
    context.api.response = requests.get(f"{API_BASE_URL}/tasks/{task_id}")
    print(f"✅ Requested task ID: {task_id}")


@when("I update the task with the following data")
def step_update_task(context):
    """Update task with data from table"""
    task_data = {}

    for row in context.table:
        field = row["field"]
        value = row["value"]

        if field == "category_id":
            task_data[field] = int(value)
        else:
            task_data[field] = value

    task_id = context.api.last_task_id or context.api.created_tasks[0]["id"]

    context.api.response = requests.put(
        f"{API_BASE_URL}/tasks/{task_id}",
        json=task_data,
        headers={"Content-Type": "application/json"},
    )

    print(f"✅ Updated task ID: {task_id}")


@when("I delete the task")
def step_delete_task(context):
    """Delete the task"""
    task_id = context.api.last_task_id or context.api.created_tasks[0]["id"]
    context.api.response = requests.delete(f"{API_BASE_URL}/tasks/{task_id}")
    print(f"✅ Deleted task ID: {task_id}")


@when("I mark the task as completed")
def step_mark_task_completed(context):
    """Mark task as completed"""
    task_id = context.api.last_task_id or context.api.created_tasks[0]["id"]
    context.api.response = requests.post(f"{API_BASE_URL}/tasks/{task_id}/complete")
    print(f"✅ Marked task {task_id} as completed")


@when("I mark the task as in progress")
def step_mark_task_in_progress(context):
    """Mark task as in progress"""
    task_id = context.api.last_task_id or context.api.created_tasks[0]["id"]
    context.api.response = requests.post(f"{API_BASE_URL}/tasks/{task_id}/start")
    print(f"✅ Marked task {task_id} as in progress")


@when('I request tasks with {filter_type} "{value}"')
def step_filter_tasks(context, filter_type, value):
    """Filter tasks by various criteria"""
    params = {filter_type: value}
    context.api.response = requests.get(f"{API_BASE_URL}/tasks", params=params)
    print(f"✅ Filtered tasks by {filter_type}: {value}")


@when('I search tasks with text "{search_text}"')
def step_search_tasks(context, search_text):
    """Search tasks by text"""
    params = {"search": search_text}
    context.api.response = requests.get(f"{API_BASE_URL}/tasks", params=params)
    print(f"✅ Searched tasks for: {search_text}")


@when("I request a task with ID {task_id:d}")
def step_get_nonexistent_task(context, task_id):
    """Request non-existent task"""
    context.api.response = requests.get(f"{API_BASE_URL}/tasks/{task_id}")
    print(f"✅ Requested non-existent task ID: {task_id}")


# ===============================
# Category Steps
# ===============================


@when("I create a category with the following data")
def step_create_category(context):
    """Create a category with data from table"""
    category_data = {}

    for row in context.table:
        field = row["field"]
        value = row["value"]
        category_data[field] = value

    context.api.response = requests.post(
        f"{API_BASE_URL}/categories",
        json=category_data,
        headers={"Content-Type": "application/json"},
    )

    if context.api.response.status_code == 201:
        category = context.api.response.json()["category"]
        context.api.last_category_id = category["id"]
        print(
            f"✅ Category creation attempted: {category['name']} (ID: {category['id']})"
        )
    else:
        print(f"❌ Category creation failed: {context.api.response.text}")


@when("I request all categories")
def step_get_all_categories(context):
    """Request all categories from API"""
    context.api.response = requests.get(f"{API_BASE_URL}/categories")
    print("✅ Requested all categories")


@when("I request the category by ID")
def step_get_category_by_id(context):
    """Request specific category by ID"""
    category_id = (
        context.api.last_category_id or context.api.created_categories[0]["id"]
    )
    context.api.response = requests.get(f"{API_BASE_URL}/categories/{category_id}")
    print(f"✅ Requested category ID: {category_id}")


@when("I update the category with the following data")
def step_update_category(context):
    """Update category with data from table"""
    category_data = {}

    for row in context.table:
        field = row["field"]
        value = row["value"]
        category_data[field] = value

    category_id = (
        context.api.last_category_id or context.api.created_categories[0]["id"]
    )

    context.api.response = requests.put(
        f"{API_BASE_URL}/categories/{category_id}",
        json=category_data,
        headers={"Content-Type": "application/json"},
    )

    print(f"✅ Updated category ID: {category_id}")


@when("I delete the category")
def step_delete_category(context):
    """Delete the category"""
    category_id = (
        context.api.last_category_id or context.api.created_categories[0]["id"]
    )
    context.api.response = requests.delete(f"{API_BASE_URL}/categories/{category_id}")
    print(f"✅ Attempted to delete category ID: {category_id}")


@when("I force delete the category")
def step_force_delete_category(context):
    """Force delete the category"""
    category_id = (
        context.api.last_category_id or context.api.created_categories[0]["id"]
    )
    context.api.response = requests.delete(
        f"{API_BASE_URL}/categories/{category_id}?force=true"
    )
    print(f"✅ Force deleted category ID: {category_id}")


# ===============================
# Assertion Steps
# ===============================


@then("the task should be created successfully")
def step_verify_task_created(context):
    """Verify task was created successfully"""
    assert context.api.response.status_code == 201
    data = context.api.response.json()
    assert "task" in data
    assert data["message"] == "Task created successfully"
    print("✅ Task created successfully")


@then("the category should be created successfully")
def step_verify_category_created(context):
    """Verify category was created successfully"""
    assert context.api.response.status_code == 201
    data = context.api.response.json()
    assert "category" in data
    assert data["message"] == "Category created successfully"
    print("✅ Category created successfully")


@then('the task should have default priority "{priority}"')
def step_verify_task_default_priority(context, priority):
    """Verify task has default priority"""
    data = context.api.response.json()
    assert data["task"]["priority"] == priority
    print(f"✅ Task has default priority: {priority}")


@then('the task should have default status "{status}"')
def step_verify_task_default_status(context, status):
    """Verify task has default status"""
    data = context.api.response.json()
    assert data["task"]["status"] == status
    print(f"✅ Task has default status: {status}")


@then('the task should have {field} "{value}"')
def step_verify_task_field(context, field, value):
    """Verify task has specific field value"""
    data = context.api.response.json()
    task = data.get("task", data)  # Handle both create response and get response

    if field in ["category_id"]:
        expected_value = int(value)
    else:
        expected_value = value

    assert task[field] == expected_value
    print(f"✅ Task has {field}: {expected_value}")


@then('the category should have {field} "{value}"')
def step_verify_category_field(context, field, value):
    """Verify category has specific field value"""
    data = context.api.response.json()
    category = data.get(
        "category", data
    )  # Handle both create response and get response
    assert category[field] == value
    print(f"✅ Category has {field}: {value}")


@then("the request should fail with status code {code:d}")
def step_verify_error_code(context, code):
    """Verify request failed with specific status code"""
    assert context.api.response.status_code == code
    print(f"✅ Request failed with expected status code: {code}")


@then('the error message should contain "{text}"')
def step_verify_error_message(context, text):
    """Verify error message contains specific text"""
    data = context.api.response.json()
    error_text = str(data.get("error", "")) + str(data.get("details", ""))
    assert text.lower() in error_text.lower()
    print(f"✅ Error message contains: {text}")


@then("I should get {count:d} task(s)")
def step_verify_task_count(context, count):
    """Verify number of tasks returned"""
    assert context.api.response.status_code == 200
    data = context.api.response.json()
    assert data["count"] == count
    assert len(data["tasks"]) == count
    print(f"✅ Got {count} task(s) as expected")


@then("I should get {count:d} categories")
def step_verify_category_count(context, count):
    """Verify number of categories returned"""
    assert context.api.response.status_code == 200
    data = context.api.response.json()
    assert data["count"] == count
    assert len(data["categories"]) == count
    print(f"✅ Got {count} categories as expected")


@then("the response should include task details")
def step_verify_task_details(context):
    """Verify response includes task details"""
    data = context.api.response.json()
    task = data["task"]
    required_fields = ["id", "title", "priority", "status", "created_at"]
    for field in required_fields:
        assert field in task
    print("✅ Response includes all required task details")


@then("the response should include category details")
def step_verify_category_details(context):
    """Verify response includes category details"""
    data = context.api.response.json()
    category = data["category"]
    required_fields = ["id", "name", "color", "created_at"]
    for field in required_fields:
        assert field in category
    print("✅ Response includes all required category details")


@then("the task should have a completed_at timestamp")
def step_verify_completed_timestamp(context):
    """Verify task has completed_at timestamp"""
    data = context.api.response.json()
    task = data.get("task", data)
    assert task["completed_at"] is not None
    print("✅ Task has completed_at timestamp")


@then("the task should not have a completed_at timestamp")
def step_verify_no_completed_timestamp(context):
    """Verify task does not have completed_at timestamp"""
    data = context.api.response.json()
    task = data.get("task", data)
    assert task["completed_at"] is None
    print("✅ Task does not have completed_at timestamp")


@then("the task should be updated successfully")
def step_verify_task_updated(context):
    """Verify task was updated successfully"""
    assert context.api.response.status_code == 200
    data = context.api.response.json()
    assert data["message"] == "Task updated successfully"
    print("✅ Task updated successfully")


@then("the category should be updated successfully")
def step_verify_category_updated(context):
    """Verify category was updated successfully"""
    assert context.api.response.status_code == 200
    data = context.api.response.json()
    assert data["message"] == "Category updated successfully"
    print("✅ Category updated successfully")


@then("the task should be deleted successfully")
def step_verify_task_deleted(context):
    """Verify task was deleted successfully"""
    assert context.api.response.status_code == 200
    data = context.api.response.json()
    assert data["message"] == "Task deleted successfully"
    print("✅ Task deleted successfully")


@then("the category should be deleted successfully")
def step_verify_category_deleted(context):
    """Verify category was deleted successfully"""
    assert context.api.response.status_code == 200
    data = context.api.response.json()
    assert data["message"] == "Category deleted successfully"
    print("✅ Category deleted successfully")


@then("the task should no longer exist in the system")
def step_verify_task_not_exists(context):
    """Verify task no longer exists"""
    task_id = context.api.last_task_id
    response = requests.get(f"{API_BASE_URL}/tasks/{task_id}")
    assert response.status_code == 404
    print(f"✅ Task {task_id} no longer exists")


@then("the category should no longer exist in the system")
def step_verify_category_not_exists(context):
    """Verify category no longer exists"""
    category_id = context.api.last_category_id
    response = requests.get(f"{API_BASE_URL}/categories/{category_id}")
    assert response.status_code == 404
    print(f"✅ Category {category_id} no longer exists")
