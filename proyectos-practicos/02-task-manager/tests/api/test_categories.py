# Task Manager API - Category API Tests
# Unit tests for category-related API endpoints

import json

import pytest


class TestCategoryAPI:
    """Test cases for Category API endpoints"""

    def test_get_categories_empty(self, client):
        """Test getting categories when database is empty"""
        response = client.get("/api/categories")
        assert response.status_code == 200

        data = json.loads(response.data)
        assert data["categories"] == []
        assert data["count"] == 0

    def test_get_categories_with_data(self, client, db_with_data):
        """Test getting categories when database has data"""
        response = client.get("/api/categories")
        assert response.status_code == 200

        data = json.loads(response.data)
        assert len(data["categories"]) == 2
        assert data["count"] == 2

        # Check category structure
        category = data["categories"][0]
        required_fields = [
            "id",
            "name",
            "description",
            "color",
            "created_at",
            "task_count",
        ]
        for field in required_fields:
            assert field in category

    def test_get_category_by_id(self, client, db_with_data):
        """Test getting a specific category by ID"""
        response = client.get("/api/categories/1")
        assert response.status_code == 200

        data = json.loads(response.data)
        assert data["id"] == 1
        assert data["name"] == "Work"
        assert data["description"] == "Work tasks"
        assert data["color"] == "#007bff"

    def test_get_category_not_found(self, client):
        """Test getting non-existent category"""
        response = client.get("/api/categories/999")
        assert response.status_code == 404

    def test_create_category_minimal(self, client, api_headers):
        """Test creating category with minimal data"""
        category_data = {"name": "New Category"}

        response = client.post(
            "/api/categories", data=json.dumps(category_data), headers=api_headers
        )
        assert response.status_code == 201

        data = json.loads(response.data)
        assert data["message"] == "Category created successfully"
        assert data["category"]["name"] == "New Category"
        assert data["category"]["color"] == "#007bff"  # Default color

    def test_create_category_complete(self, client, api_headers):
        """Test creating category with complete data"""
        category_data = {
            "name": "Complete Category",
            "description": "Category with all fields",
            "color": "#ff5733",
        }

        response = client.post(
            "/api/categories", data=json.dumps(category_data), headers=api_headers
        )
        assert response.status_code == 201

        data = json.loads(response.data)
        category = data["category"]
        assert category["name"] == "Complete Category"
        assert category["description"] == "Category with all fields"
        assert category["color"] == "#ff5733"

    def test_create_category_duplicate_name(self, client, db_with_data, api_headers):
        """Test creating category with duplicate name"""
        category_data = {"name": "Work"}  # Already exists

        response = client.post(
            "/api/categories", data=json.dumps(category_data), headers=api_headers
        )
        assert response.status_code == 409

        data = json.loads(response.data)
        assert "Category name already exists" in data["error"]
        assert "existing_category_id" in data

    def test_create_category_invalid_data(self, client, api_headers):
        """Test creating category with invalid data"""
        # Empty name
        category_data = {"name": ""}
        response = client.post(
            "/api/categories", data=json.dumps(category_data), headers=api_headers
        )
        assert response.status_code == 400

        # Name too short
        category_data = {"name": "A"}
        response = client.post(
            "/api/categories", data=json.dumps(category_data), headers=api_headers
        )
        assert response.status_code == 400

        # Invalid color format
        category_data = {"name": "Test", "color": "invalid"}
        response = client.post(
            "/api/categories", data=json.dumps(category_data), headers=api_headers
        )
        assert response.status_code == 400

    def test_update_category(self, client, db_with_data, api_headers):
        """Test updating an existing category"""
        update_data = {
            "name": "Updated Category",
            "description": "Updated description",
            "color": "#ff5733",
        }

        response = client.put(
            "/api/categories/1", data=json.dumps(update_data), headers=api_headers
        )
        assert response.status_code == 200

        data = json.loads(response.data)
        category = data["category"]
        assert category["name"] == "Updated Category"
        assert category["description"] == "Updated description"
        assert category["color"] == "#ff5733"

    def test_update_category_duplicate_name(self, client, db_with_data, api_headers):
        """Test updating category with existing name"""
        update_data = {"name": "Personal"}  # Already exists (category 2)

        response = client.put(
            "/api/categories/1", data=json.dumps(update_data), headers=api_headers
        )
        assert response.status_code == 409

        data = json.loads(response.data)
        assert "Category name already exists" in data["error"]

    def test_update_category_not_found(self, client, api_headers):
        """Test updating non-existent category"""
        update_data = {"name": "Updated Category"}

        response = client.put(
            "/api/categories/999", data=json.dumps(update_data), headers=api_headers
        )
        assert response.status_code == 404

    def test_delete_category_empty(self, client, api_headers):
        """Test deleting category without tasks"""
        # Create category without tasks
        category_data = {"name": "Empty Category"}
        response = client.post(
            "/api/categories", data=json.dumps(category_data), headers=api_headers
        )
        category_id = json.loads(response.data)["category"]["id"]

        # Delete category
        response = client.delete(f"/api/categories/{category_id}")
        assert response.status_code == 200

        data = json.loads(response.data)
        assert data["message"] == "Category deleted successfully"
        assert "deleted_category" in data

        # Verify category is deleted
        response = client.get(f"/api/categories/{category_id}")
        assert response.status_code == 404

    def test_delete_category_with_tasks(self, client, db_with_data):
        """Test deleting category that has tasks (should fail)"""
        response = client.delete("/api/categories/1")  # Has tasks
        assert response.status_code == 409

        data = json.loads(response.data)
        assert "Cannot delete category with existing tasks" in data["error"]
        assert "task_count" in data
        assert "suggestion" in data

    def test_delete_category_with_tasks_force(self, client, db_with_data):
        """Test force deleting category with tasks"""
        response = client.delete("/api/categories/1?force=true")
        assert response.status_code == 200

        data = json.loads(response.data)
        assert data["message"] == "Category deleted successfully"
        assert data["force_delete"] is True

        # Verify category is deleted
        response = client.get("/api/categories/1")
        assert response.status_code == 404

        # Verify associated tasks are also deleted
        response = client.get("/api/tasks?category_id=1")
        data = json.loads(response.data)
        assert data["count"] == 0

    def test_delete_category_not_found(self, client):
        """Test deleting non-existent category"""
        response = client.delete("/api/categories/999")
        assert response.status_code == 404

    def test_category_validation_name_too_long(self, client, api_headers):
        """Test category creation with name too long"""
        category_data = {"name": "a" * 51}  # Over 50 character limit

        response = client.post(
            "/api/categories", data=json.dumps(category_data), headers=api_headers
        )
        assert response.status_code == 400

        data = json.loads(response.data)
        assert "Category name must be 50 characters or less" in str(data["details"])

    def test_category_validation_description_too_long(self, client, api_headers):
        """Test category creation with description too long"""
        category_data = {
            "name": "Test Category",
            "description": "a" * 201,  # Over 200 character limit
        }

        response = client.post(
            "/api/categories", data=json.dumps(category_data), headers=api_headers
        )
        assert response.status_code == 400

        data = json.loads(response.data)
        assert "Category description must be 200 characters or less" in str(
            data["details"]
        )

    def test_category_validation_invalid_name_chars(self, client, api_headers):
        """Test category creation with invalid characters in name"""
        category_data = {"name": "Invalid@Name!"}  # Special characters not allowed

        response = client.post(
            "/api/categories", data=json.dumps(category_data), headers=api_headers
        )
        assert response.status_code == 400

        data = json.loads(response.data)
        assert (
            "can only contain letters, numbers, spaces, hyphens, and underscores"
            in str(data["details"])
        )

    def test_category_task_count(self, client, db_with_data):
        """Test that category returns correct task count"""
        response = client.get("/api/categories/1")  # Work category has 1 task
        assert response.status_code == 200

        data = json.loads(response.data)
        assert data["task_count"] == 1

        response = client.get("/api/categories/2")  # Personal category has 2 tasks
        assert response.status_code == 200

        data = json.loads(response.data)
        assert data["task_count"] == 2


@pytest.mark.integration
class TestCategoryIntegration:
    """Integration tests for category workflows"""

    def test_category_lifecycle(self, client, api_headers):
        """Test complete category lifecycle: create -> update -> delete"""
        # Create category
        category_data = {
            "name": "Lifecycle Test Category",
            "description": "Testing full lifecycle",
            "color": "#ff5733",
        }

        response = client.post(
            "/api/categories", data=json.dumps(category_data), headers=api_headers
        )
        assert response.status_code == 201
        category_id = json.loads(response.data)["category"]["id"]

        # Update category
        update_data = {
            "name": "Updated Lifecycle Category",
            "description": "Updated description",
            "color": "#28a745",
        }

        response = client.put(
            f"/api/categories/{category_id}",
            data=json.dumps(update_data),
            headers=api_headers,
        )
        assert response.status_code == 200

        # Verify update
        response = client.get(f"/api/categories/{category_id}")
        assert response.status_code == 200
        category = json.loads(response.data)
        assert category["name"] == "Updated Lifecycle Category"
        assert category["description"] == "Updated description"
        assert category["color"] == "#28a745"

        # Delete category
        response = client.delete(f"/api/categories/{category_id}")
        assert response.status_code == 200

        # Verify deleted
        response = client.get(f"/api/categories/{category_id}")
        assert response.status_code == 404

    def test_category_with_tasks_lifecycle(self, client, db_with_data, api_headers):
        """Test category lifecycle when it has associated tasks"""
        # Create task in existing category
        task_data = {"title": "Test Task for Category", "category_id": 1}

        response = client.post(
            "/api/tasks", data=json.dumps(task_data), headers=api_headers
        )
        assert response.status_code == 201

        # Verify category shows increased task count
        response = client.get("/api/categories/1")
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data["task_count"] == 2  # Was 1, now should be 2

        # Try to delete category with tasks (should fail)
        response = client.delete("/api/categories/1")
        assert response.status_code == 409

        # Force delete category (should succeed and cascade delete tasks)
        response = client.delete("/api/categories/1?force=true")
        assert response.status_code == 200

        # Verify tasks are also deleted
        response = client.get("/api/tasks?category_id=1")
        data = json.loads(response.data)
        assert data["count"] == 0
