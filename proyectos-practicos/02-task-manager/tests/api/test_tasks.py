# Task Manager API - Task API Tests
# Unit tests for task-related API endpoints

import json

import pytest


class TestTaskAPI:
    """Test cases for Task API endpoints"""

    def test_health_check(self, client):
        """Test API health check endpoint"""
        response = client.get("/api/health")
        assert response.status_code == 200

        data = json.loads(response.data)
        assert data["status"] == "healthy"
        assert "database_stats" in data
        assert "timestamp" in data

    def test_get_tasks_empty(self, client):
        """Test getting tasks when database is empty"""
        response = client.get("/api/tasks")
        assert response.status_code == 200

        data = json.loads(response.data)
        assert data["tasks"] == []
        assert data["count"] == 0

    def test_get_tasks_with_data(self, client, db_with_data):
        """Test getting tasks when database has data"""
        response = client.get("/api/tasks")
        assert response.status_code == 200

        data = json.loads(response.data)
        assert len(data["tasks"]) == 3
        assert data["count"] == 3

        # Check task structure
        task = data["tasks"][0]
        required_fields = [
            "id",
            "title",
            "description",
            "priority",
            "status",
            "created_at",
            "updated_at",
            "category_id",
            "category_name",
        ]
        for field in required_fields:
            assert field in task

    def test_get_task_by_id(self, client, db_with_data):
        """Test getting a specific task by ID"""
        response = client.get("/api/tasks/1")
        assert response.status_code == 200

        data = json.loads(response.data)
        assert data["id"] == 1
        assert data["title"] == "Complete project"
        assert data["priority"] == "high"
        assert data["status"] == "in_progress"

    def test_get_task_not_found(self, client):
        """Test getting non-existent task"""
        response = client.get("/api/tasks/999")
        assert response.status_code == 404

    def test_create_task_minimal(self, client, api_headers):
        """Test creating task with minimal data"""
        task_data = {"title": "New Task"}

        response = client.post(
            "/api/tasks", data=json.dumps(task_data), headers=api_headers
        )
        assert response.status_code == 201

        data = json.loads(response.data)
        assert data["message"] == "Task created successfully"
        assert data["task"]["title"] == "New Task"
        assert data["task"]["priority"] == "medium"  # Default
        assert data["task"]["status"] == "pending"  # Default

    def test_create_task_complete(self, client, db_with_data, api_headers):
        """Test creating task with complete data"""
        task_data = {
            "title": "Complete Task",
            "description": "Task with all fields",
            "priority": "high",
            "status": "in_progress",
            "category_id": 1,
            "due_date": "2024-12-31",
        }

        response = client.post(
            "/api/tasks", data=json.dumps(task_data), headers=api_headers
        )
        assert response.status_code == 201

        data = json.loads(response.data)
        task = data["task"]
        assert task["title"] == "Complete Task"
        assert task["description"] == "Task with all fields"
        assert task["priority"] == "high"
        assert task["status"] == "in_progress"
        assert task["category_id"] == 1
        assert task["due_date"] == "2024-12-31"

    def test_create_task_invalid_data(self, client, api_headers):
        """Test creating task with invalid data"""
        # Empty title
        task_data = {"title": ""}
        response = client.post(
            "/api/tasks", data=json.dumps(task_data), headers=api_headers
        )
        assert response.status_code == 400

        # Invalid priority
        task_data = {"title": "Test", "priority": "invalid"}
        response = client.post(
            "/api/tasks", data=json.dumps(task_data), headers=api_headers
        )
        assert response.status_code == 400

        # Invalid status
        task_data = {"title": "Test", "status": "invalid"}
        response = client.post(
            "/api/tasks", data=json.dumps(task_data), headers=api_headers
        )
        assert response.status_code == 400

    def test_update_task(self, client, db_with_data, api_headers):
        """Test updating an existing task"""
        update_data = {
            "title": "Updated Task",
            "description": "Updated description",
            "priority": "low",
            "status": "completed",
        }

        response = client.put(
            "/api/tasks/1", data=json.dumps(update_data), headers=api_headers
        )
        assert response.status_code == 200

        data = json.loads(response.data)
        task = data["task"]
        assert task["title"] == "Updated Task"
        assert task["description"] == "Updated description"
        assert task["priority"] == "low"
        assert task["status"] == "completed"
        assert task["completed_at"] is not None  # Should be set when completed

    def test_update_task_not_found(self, client, api_headers):
        """Test updating non-existent task"""
        update_data = {"title": "Updated Task"}

        response = client.put(
            "/api/tasks/999", data=json.dumps(update_data), headers=api_headers
        )
        assert response.status_code == 404

    def test_delete_task(self, client, db_with_data):
        """Test deleting a task"""
        response = client.delete("/api/tasks/1")
        assert response.status_code == 200

        data = json.loads(response.data)
        assert data["message"] == "Task deleted successfully"
        assert "deleted_task" in data

        # Verify task is deleted
        response = client.get("/api/tasks/1")
        assert response.status_code == 404

    def test_delete_task_not_found(self, client):
        """Test deleting non-existent task"""
        response = client.delete("/api/tasks/999")
        assert response.status_code == 404

    def test_complete_task(self, client, db_with_data):
        """Test marking task as completed"""
        response = client.post("/api/tasks/1/complete")
        assert response.status_code == 200

        data = json.loads(response.data)
        assert data["message"] == "Task marked as completed"
        assert data["task"]["status"] == "completed"
        assert data["task"]["completed_at"] is not None

    def test_start_task(self, client, db_with_data):
        """Test marking task as in progress"""
        response = client.post("/api/tasks/2/start")
        assert response.status_code == 200

        data = json.loads(response.data)
        assert data["message"] == "Task marked as in progress"
        assert data["task"]["status"] == "in_progress"
        assert data["task"]["completed_at"] is None

    def test_filter_tasks_by_category(self, client, db_with_data):
        """Test filtering tasks by category"""
        response = client.get("/api/tasks?category_id=1")
        assert response.status_code == 200

        data = json.loads(response.data)
        assert data["count"] == 1
        assert data["tasks"][0]["category_id"] == 1
        assert data["filters_applied"]["category_id"] == 1

    def test_filter_tasks_by_priority(self, client, db_with_data):
        """Test filtering tasks by priority"""
        response = client.get("/api/tasks?priority=high")
        assert response.status_code == 200

        data = json.loads(response.data)
        assert data["count"] == 1
        assert data["tasks"][0]["priority"] == "high"
        assert data["filters_applied"]["priority"] == "high"

    def test_filter_tasks_by_status(self, client, db_with_data):
        """Test filtering tasks by status"""
        response = client.get("/api/tasks?status=completed")
        assert response.status_code == 200

        data = json.loads(response.data)
        assert data["count"] == 1
        assert data["tasks"][0]["status"] == "completed"
        assert data["filters_applied"]["status"] == "completed"

    def test_search_tasks(self, client, db_with_data):
        """Test searching tasks by title/description"""
        response = client.get("/api/tasks?search=project")
        assert response.status_code == 200

        data = json.loads(response.data)
        assert data["count"] == 1
        assert "project" in data["tasks"][0]["title"].lower()
        assert data["filters_applied"]["search"] == "project"

    def test_filter_tasks_invalid_priority(self, client):
        """Test filtering with invalid priority"""
        response = client.get("/api/tasks?priority=invalid")
        assert response.status_code == 400

        data = json.loads(response.data)
        assert "Invalid priority value" in data["error"]
        assert "valid_priorities" in data

    def test_filter_tasks_invalid_status(self, client):
        """Test filtering with invalid status"""
        response = client.get("/api/tasks?status=invalid")
        assert response.status_code == 400

        data = json.loads(response.data)
        assert "Invalid status value" in data["error"]
        assert "valid_statuses" in data

    def test_create_task_no_json(self, client):
        """Test creating task without JSON data"""
        response = client.post("/api/tasks", data="not json")
        assert response.status_code == 400

    def test_task_validation_title_too_long(self, client, api_headers):
        """Test task creation with title too long"""
        task_data = {"title": "a" * 101}  # Over 100 character limit

        response = client.post(
            "/api/tasks", data=json.dumps(task_data), headers=api_headers
        )
        assert response.status_code == 400

        data = json.loads(response.data)
        assert "Title must be 100 characters or less" in str(data["details"])

    def test_task_validation_title_too_short(self, client, api_headers):
        """Test task creation with title too short"""
        task_data = {"title": "ab"}  # Under 3 character minimum

        response = client.post(
            "/api/tasks", data=json.dumps(task_data), headers=api_headers
        )
        assert response.status_code == 400

        data = json.loads(response.data)
        assert "Title must be at least 3 characters long" in str(data["details"])


@pytest.mark.integration
class TestTaskIntegration:
    """Integration tests for task workflows"""

    def test_task_lifecycle(self, client, db_with_data, api_headers):
        """Test complete task lifecycle: create -> update -> complete -> delete"""
        # Create task
        task_data = {
            "title": "Lifecycle Test Task",
            "description": "Testing full lifecycle",
            "priority": "medium",
            "status": "pending",
            "category_id": 1,
        }

        response = client.post(
            "/api/tasks", data=json.dumps(task_data), headers=api_headers
        )
        assert response.status_code == 201
        task_id = json.loads(response.data)["task"]["id"]

        # Update task
        update_data = {
            "title": "Updated Lifecycle Task",
            "priority": "high",
            "status": "in_progress",
        }

        response = client.put(
            f"/api/tasks/{task_id}", data=json.dumps(update_data), headers=api_headers
        )
        assert response.status_code == 200

        # Complete task
        response = client.post(f"/api/tasks/{task_id}/complete")
        assert response.status_code == 200

        # Verify completed
        response = client.get(f"/api/tasks/{task_id}")
        assert response.status_code == 200
        task = json.loads(response.data)
        assert task["status"] == "completed"
        assert task["completed_at"] is not None

        # Delete task
        response = client.delete(f"/api/tasks/{task_id}")
        assert response.status_code == 200

        # Verify deleted
        response = client.get(f"/api/tasks/{task_id}")
        assert response.status_code == 404
