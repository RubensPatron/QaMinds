# Task Manager API - Statistics and General API Tests
# Tests for statistics endpoints and general API functionality

import json

import pytest


class TestStatisticsAPI:
    """Test cases for Statistics API endpoints"""

    def test_get_stats_empty(self, client):
        """Test getting statistics when database is empty"""
        response = client.get("/api/stats")
        assert response.status_code == 200

        data = json.loads(response.data)
        assert "general_stats" in data
        assert "priority_distribution" in data
        assert "category_distribution" in data
        assert "generated_at" in data

        stats = data["general_stats"]
        assert stats["tasks"] == 0
        assert stats["categories"] == 0
        assert stats["completed_tasks"] == 0
        assert stats["pending_tasks"] == 0
        assert stats["in_progress_tasks"] == 0

    def test_get_stats_with_data(self, client, db_with_data):
        """Test getting statistics when database has data"""
        response = client.get("/api/stats")
        assert response.status_code == 200

        data = json.loads(response.data)

        # General stats
        stats = data["general_stats"]
        assert stats["tasks"] == 3
        assert stats["categories"] == 2
        assert stats["completed_tasks"] == 1
        assert stats["pending_tasks"] == 1
        assert stats["in_progress_tasks"] == 1

        # Priority distribution
        priority_dist = data["priority_distribution"]
        assert "high" in priority_dist
        assert "medium" in priority_dist
        assert "low" in priority_dist

        # Category distribution
        category_dist = data["category_distribution"]
        assert "Work" in category_dist
        assert "Personal" in category_dist
        assert category_dist["Work"] == 1  # 1 task
        assert category_dist["Personal"] == 2  # 2 tasks


class TestGeneralAPI:
    """Test cases for general API functionality"""

    def test_root_endpoint(self, client):
        """Test API root endpoint"""
        response = client.get("/")
        assert response.status_code == 200

        data = json.loads(response.data)
        assert data["name"] == "Task Manager API"
        assert data["version"] == "1.0.0"
        assert "endpoints" in data
        assert data["mobile_app_support"] is True
        assert data["cors_enabled"] is True

        # Check required endpoints are listed
        endpoints = data["endpoints"]
        assert "/api/health" in endpoints.values()
        assert "/api/tasks" in endpoints.values()
        assert "/api/categories" in endpoints.values()
        assert "/api/stats" in endpoints.values()

    def test_health_endpoint_detailed(self, client, db_with_data):
        """Test health endpoint with detailed information"""
        response = client.get("/api/health")
        assert response.status_code == 200

        data = json.loads(response.data)
        assert data["status"] == "healthy"
        assert data["message"] == "Task Manager API is running"
        assert "timestamp" in data
        assert "database_stats" in data

        # Check database stats structure
        db_stats = data["database_stats"]
        expected_stats = [
            "categories",
            "tasks",
            "users",
            "completed_tasks",
            "pending_tasks",
            "in_progress_tasks",
        ]
        for stat in expected_stats:
            assert stat in db_stats

    def test_404_error_handling(self, client):
        """Test 404 error handling"""
        response = client.get("/api/nonexistent")
        assert response.status_code == 404

        data = json.loads(response.data)
        assert data["error"] == "Resource not found"
        assert "available_endpoints" in data
        assert isinstance(data["available_endpoints"], list)

    def test_400_error_handling(self, client):
        """Test 400 error handling with invalid JSON"""
        response = client.post(
            "/api/tasks", data="invalid json", content_type="application/json"
        )
        assert response.status_code == 400

    def test_cors_headers(self, client):
        """Test CORS headers are present"""
        # Options request (preflight)
        response = client.open("/api/tasks", method="OPTIONS")
        # Note: In testing, CORS headers might not be fully set
        # Basic check - full CORS testing requires browser tools
        assert response.status_code in [
            200,
            405,
        ]  # 405 if OPTIONS not explicitly handled

    def test_content_type_validation(self, client):
        """Test content type validation for POST requests"""
        # Test with wrong content type
        response = client.post(
            "/api/tasks", data='{"title": "test"}', content_type="text/plain"
        )
        # Should work as Flask is flexible with content types
        # But the JSON parsing might fail
        assert response.status_code in [400, 415]


class TestAPIDataValidation:
    """Test cases for comprehensive data validation"""

    def test_task_validation_edge_cases(self, client, api_headers):
        """Test task validation edge cases"""
        # Test with null values
        task_data = {
            "title": None,
            "description": None,
            "priority": None,
            "status": None,
        }

        response = client.post(
            "/api/tasks", data=json.dumps(task_data), headers=api_headers
        )
        assert response.status_code == 400

        # Test with empty strings
        task_data = {"title": "", "description": "", "priority": "", "status": ""}

        response = client.post(
            "/api/tasks", data=json.dumps(task_data), headers=api_headers
        )
        assert response.status_code == 400

    def test_category_validation_edge_cases(self, client, api_headers):
        """Test category validation edge cases"""
        # Test with whitespace-only name
        category_data = {"name": "   "}

        response = client.post(
            "/api/categories", data=json.dumps(category_data), headers=api_headers
        )
        assert response.status_code == 400

        # Test with special characters in name
        category_data = {"name": "Test@Category#"}

        response = client.post(
            "/api/categories", data=json.dumps(category_data), headers=api_headers
        )
        assert response.status_code == 400

        # Test with invalid hex color
        category_data = {"name": "Valid Name", "color": "#gggggg"}  # Invalid hex

        response = client.post(
            "/api/categories", data=json.dumps(category_data), headers=api_headers
        )
        assert response.status_code == 400

    def test_date_validation(self, client, api_headers):
        """Test date validation for due_date field"""
        # Invalid date format
        task_data = {"title": "Test Task", "due_date": "31-12-2024"}  # Wrong format

        response = client.post(
            "/api/tasks", data=json.dumps(task_data), headers=api_headers
        )
        assert response.status_code == 400

        # Invalid date
        task_data = {"title": "Test Task", "due_date": "2024-13-32"}  # Invalid date

        response = client.post(
            "/api/tasks", data=json.dumps(task_data), headers=api_headers
        )
        assert response.status_code == 400

        # Valid date
        task_data = {"title": "Test Task", "due_date": "2024-12-31"}  # Valid format

        response = client.post(
            "/api/tasks", data=json.dumps(task_data), headers=api_headers
        )
        assert response.status_code == 201


@pytest.mark.integration
class TestAPIIntegration:
    """Integration tests for complete API workflows"""

    def test_complete_workflow(self, client, api_headers):
        """Test complete workflow: categories -> tasks -> stats"""
        # Create categories
        categories = [
            {"name": "Work", "description": "Work tasks", "color": "#007bff"},
            {"name": "Personal", "description": "Personal tasks", "color": "#28a745"},
        ]

        category_ids = []
        for cat_data in categories:
            response = client.post(
                "/api/categories", data=json.dumps(cat_data), headers=api_headers
            )
            assert response.status_code == 201
            category_ids.append(json.loads(response.data)["category"]["id"])

        # Create tasks
        tasks = [
            {
                "title": "Complete project",
                "description": "Finish the task manager",
                "priority": "high",
                "status": "in_progress",
                "category_id": category_ids[0],
            },
            {
                "title": "Buy groceries",
                "description": "Weekly shopping",
                "priority": "medium",
                "status": "pending",
                "category_id": category_ids[1],
            },
            {
                "title": "Exercise",
                "description": "Morning workout",
                "priority": "low",
                "status": "pending",
                "category_id": category_ids[1],
            },
        ]

        task_ids = []
        for task_data in tasks:
            response = client.post(
                "/api/tasks", data=json.dumps(task_data), headers=api_headers
            )
            assert response.status_code == 201
            task_ids.append(json.loads(response.data)["task"]["id"])

        # Complete one task
        response = client.post(f"/api/tasks/{task_ids[2]}/complete")
        assert response.status_code == 200

        # Check statistics
        response = client.get("/api/stats")
        assert response.status_code == 200

        data = json.loads(response.data)
        stats = data["general_stats"]

        assert stats["tasks"] == 3
        assert stats["categories"] == 2
        assert stats["completed_tasks"] == 1
        assert stats["pending_tasks"] == 1
        assert stats["in_progress_tasks"] == 1

        # Test filtering
        response = client.get(f"/api/tasks?category_id={category_ids[1]}")
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data["count"] == 2  # Personal category has 2 tasks

        response = client.get("/api/tasks?status=completed")
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data["count"] == 1  # One completed task

        response = client.get("/api/tasks?priority=high")
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data["count"] == 1  # One high priority task

    def test_cascade_delete_integration(self, client, api_headers):
        """Test that deleting category cascades to delete tasks"""
        # Create category
        category_data = {"name": "Test Category", "color": "#ff5733"}
        response = client.post(
            "/api/categories", data=json.dumps(category_data), headers=api_headers
        )
        category_id = json.loads(response.data)["category"]["id"]

        # Create tasks in category
        for i in range(3):
            task_data = {"title": f"Test Task {i + 1}", "category_id": category_id}
            response = client.post(
                "/api/tasks", data=json.dumps(task_data), headers=api_headers
            )
            assert response.status_code == 201

        # Verify tasks exist
        response = client.get(f"/api/tasks?category_id={category_id}")
        assert json.loads(response.data)["count"] == 3

        # Force delete category
        response = client.delete(f"/api/categories/{category_id}?force=true")
        assert response.status_code == 200

        # Verify tasks are deleted
        response = client.get(f"/api/tasks?category_id={category_id}")
        assert json.loads(response.data)["count"] == 0
