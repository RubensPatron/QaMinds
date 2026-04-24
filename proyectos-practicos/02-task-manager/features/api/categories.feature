# Task Manager API - BDD Features for Categories
# Behavior-driven testing scenarios for category management

Feature: Category Management
    As a mobile app user
    I want to manage task categories through the API
    So that I can organize my tasks into meaningful groups

    Background:
        Given the Task Manager API is running
        And the database is clean

    @smoke @api
    Scenario: Create a new category with minimal information
        When I create a category with the following data:
            | field | value |
            | name  | Work  |
        Then the category should be created successfully
        And the category should have name "Work"
        And the category should have default color "#007bff"
        And the response should include category details

    @api @crud
    Scenario: Create a category with complete information
        When I create a category with the following data:
            | field       | value            |
            | name        | Personal         |
            | description | Personal tasks   |
            | color       | #28a745          |
        Then the category should be created successfully
        And the category should have name "Personal"
        And the category should have description "Personal tasks"
        And the category should have color "#28a745"

    @api @validation
    Scenario Outline: Create category with invalid data
        When I create a category with the following data:
            | field       | value         |
            | name        | <name>        |
            | description | <description> |
            | color       | <color>       |
        Then the request should fail with status code <code>
        And the error message should contain "<error>"

        Examples:
            | name                                               | description | color    | code | error                           |
            |                                                    | Valid desc  | #007bff  | 400  | Category name is required       |
            | A                                                  | Valid desc  | #007bff  | 400  | at least 2 characters long      |
            | Very long category name that exceeds fifty chars  | Valid desc  | #007bff  | 400  | 50 characters or less           |
            | Invalid@Name!                                      | Valid desc  | #007bff  | 400  | letters, numbers, spaces        |
            | Valid Name                                         | Valid desc  | invalid  | 400  | valid hex color code            |

    @api @crud
    Scenario: Get all categories
        Given I have the following categories:
            | name        | description      | color   |
            | Work        | Work tasks       | #007bff |
            | Personal    | Personal tasks   | #28a745 |
            | Shopping    | Shopping lists   | #ffc107 |
        When I request all categories
        Then I should get 3 categories
        And the categories should be ordered by name

    @api @crud
    Scenario: Get a specific category
        Given I have a category with name "Test Category" and color "#ff5733"
        When I request the category by ID
        Then I should get the category details
        And the category should have name "Test Category"
        And the category should have color "#ff5733"

    @api @crud
    Scenario: Update a category
        Given I have a category with name "Original Category" and color "#007bff"
        When I update the category with the following data:
            | field       | value              |
            | name        | Updated Category   |
            | description | Updated desc       |
            | color       | #ff5733            |
        Then the category should be updated successfully
        And the category should have name "Updated Category"
        And the category should have description "Updated desc"
        And the category should have color "#ff5733"

    @api @validation
    Scenario: Update category with duplicate name
        Given I have the following categories:
            | name        | description      |
            | Work        | Work tasks       |
            | Personal    | Personal tasks   |
        When I update the "Work" category with the following data:
            | field | value    |
            | name  | Personal |
        Then the request should fail with status code 409
        And the error message should contain "already exists"

    @api @crud
    Scenario: Delete an empty category
        Given I have a category with name "Empty Category"
        And the category has no tasks
        When I delete the category
        Then the category should be deleted successfully
        And the category should no longer exist in the system

    @api @validation
    Scenario: Try to delete category with tasks
        Given I have a category with name "Busy Category"
        And the category has the following tasks:
            | title       | priority |
            | Task 1      | medium   |
            | Task 2      | high     |
        When I delete the category
        Then the request should fail with status code 409
        And the error message should contain "existing tasks"
        And the error message should suggest using force option

    @api @crud
    Scenario: Force delete category with tasks
        Given I have a category with name "Category to Force Delete"
        And the category has the following tasks:
            | title       | priority |
            | Task 1      | medium   |
            | Task 2      | high     |
        When I force delete the category
        Then the category should be deleted successfully
        And all associated tasks should be deleted
        And the category should no longer exist in the system

    @api @validation
    Scenario: Create duplicate category name
        Given I have a category with name "Existing Category"
        When I create a category with the following data:
            | field | value             |
            | name  | Existing Category |
        Then the request should fail with status code 409
        And the error message should contain "already exists"
        And the response should include the existing category ID

    @api @taskcount
    Scenario: Category task count tracking
        Given I have a category with name "Task Counter"
        And the category has no tasks initially
        When I add the following tasks to the category:
            | title       | priority |
            | Task 1      | high     |
            | Task 2      | medium   |
            | Task 3      | low      |
        Then the category should show task_count of 3
        When I delete one task from the category
        Then the category should show task_count of 2

    @api @validation
    Scenario: Handle non-existent category
        When I request a category with ID 999
        Then the request should fail with status code 404
        And the error message should indicate the resource was not found

    @api @lifecycle
    Scenario: Complete category lifecycle
        # Create
        When I create a category with the following data:
            | field       | value              |
            | name        | Lifecycle Category |
            | description | Testing lifecycle  |
            | color       | #ff5733            |
        Then the category should be created successfully

        # Update
        When I update the category with the following data:
            | field       | value                   |
            | name        | Updated Lifecycle Cat   |
            | description | Updated description     |
            | color       | #28a745                 |
        Then the category should be updated successfully
        And the category should have name "Updated Lifecycle Cat"

        # Add tasks
        When I add the following tasks to the category:
            | title       | priority |
            | Test Task 1 | high     |
            | Test Task 2 | medium   |
        Then the category should show task_count of 2

        # Force delete (with tasks)
        When I force delete the category
        Then the category should be deleted successfully
        And all associated tasks should be deleted

    @api @integration
    Scenario: Category and task integration
        Given I have a category with name "Integration Test"
        When I create tasks in the category:
            | title           | priority | status      |
            | High Task       | high     | in_progress |
            | Medium Task     | medium   | pending     |
            | Completed Task  | low      | completed   |
        Then the category should show task_count of 3
        When I filter tasks by this category
        Then I should get 3 tasks
        And all tasks should belong to the "Integration Test" category
        When I force delete the category
        Then all 3 tasks should be deleted from the system
