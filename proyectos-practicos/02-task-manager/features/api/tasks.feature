# Task Manager API - BDD Features for Tasks
# Behavior-driven testing scenarios for task management

Feature: Task Management
    As a mobile app user
    I want to manage my tasks through the API
    So that I can organize my work and personal activities

    Background:
        Given the Task Manager API is running
        And the database is clean
        And I have the following categories:
            | name     | description    | color   |
            | Work     | Work tasks     | #007bff |
            | Personal | Personal tasks | #28a745 |

    @smoke @api
    Scenario: Create a new task with minimal information
        When I create a task with the following data:
            | field | value      |
            | title | Buy coffee |
        Then the task should be created successfully
        And the task should have default priority "medium"
        And the task should have default status "pending"
        And the response should include task details

    @api @crud
    Scenario: Create a task with complete information
        When I create a task with the following data:
            | field       | value                    |
            | title       | Complete project         |
            | description | Finish the task manager  |
            | priority    | high                     |
            | status      | in_progress              |
            | category_id | 1                        |
            | due_date    | 2024-12-31               |
        Then the task should be created successfully
        And the task should have title "Complete project"
        And the task should have description "Finish the task manager"
        And the task should have priority "high"
        And the task should have status "in_progress"
        And the task should have category_id "1"
        And the task should have due_date "2024-12-31"

    @api @validation
    Scenario Outline: Create task with invalid data
        When I create a task with the following data:
            | field    | value      |
            | title    | <title>    |
            | priority | <priority> |
            | status   | <status>   |
        Then the request should fail with status code <code>
        And the error message should contain "<error>"

        Examples:
            | title              | priority | status     | code | error                               |
            |                    | medium   | pending    | 400  | Title is required                   |
            | ab                 | medium   | pending    | 400  | Title must be at least 3 characters |
            | Valid Task         | invalid  | pending    | 400  | Invalid priority                    |
            | Valid Task         | medium   | invalid    | 400  | Invalid status                      |

    @api @crud
    Scenario: Get all tasks
        Given I have the following tasks:
            | title           | priority | status      | category_id |
            | Complete work   | high     | in_progress | 1           |
            | Buy groceries   | medium   | pending     | 2           |
            | Exercise        | low      | completed   | 2           |
        When I request all tasks
        Then I should get 3 tasks
        And the tasks should be ordered by priority and creation date

    @api @crud
    Scenario: Get a specific task
        Given I have a task with title "Test Task" and priority "high"
        When I request the task by ID
        Then I should get the task details
        And the task should have title "Test Task"
        And the task should have priority "high"

    @api @crud
    Scenario: Update a task
        Given I have a task with title "Original Task" and status "pending"
        When I update the task with the following data:
            | field       | value        |
            | title       | Updated Task |
            | status      | completed    |
            | description | New desc     |
        Then the task should be updated successfully
        And the task should have title "Updated Task"
        And the task should have status "completed"
        And the task should have description "New desc"
        And the task should have a completed_at timestamp

    @api @crud
    Scenario: Delete a task
        Given I have a task with title "Task to Delete"
        When I delete the task
        Then the task should be deleted successfully
        And the task should no longer exist in the system

    @api @status
    Scenario: Mark task as completed
        Given I have a task with title "Incomplete Task" and status "pending"
        When I mark the task as completed
        Then the task should have status "completed"
        And the task should have a completed_at timestamp

    @api @status
    Scenario: Mark task as in progress
        Given I have a task with title "Pending Task" and status "pending"
        When I mark the task as in progress
        Then the task should have status "in_progress"
        And the task should not have a completed_at timestamp

    @api @filter
    Scenario Outline: Filter tasks by different criteria
        Given I have the following tasks:
            | title      | priority | status      | category_id |
            | Work Task  | high     | in_progress | 1           |
            | Home Task  | medium   | pending     | 2           |
            | Done Task  | low      | completed   | 2           |
        When I request tasks with <filter> "<value>"
        Then I should get <count> task(s)
        And all tasks should match the filter criteria

        Examples:
            | filter      | value       | count |
            | priority    | high        | 1     |
            | priority    | medium      | 1     |
            | status      | completed   | 1     |
            | status      | pending     | 1     |
            | category_id | 1           | 1     |
            | category_id | 2           | 2     |

    @api @search
    Scenario: Search tasks by text
        Given I have the following tasks:
            | title                | description           |
            | Complete Python task | Working on Python     |
            | Buy Python book      | Learning materials    |
            | Java project         | Different language    |
        When I search tasks with text "Python"
        Then I should get 2 tasks
        And all tasks should contain "Python" in title or description

    @api @validation
    Scenario: Handle non-existent task
        When I request a task with ID 999
        Then the request should fail with status code 404
        And the error message should indicate the resource was not found

    @api @lifecycle
    Scenario: Complete task lifecycle
        # Create
        When I create a task with the following data:
            | field    | value          |
            | title    | Lifecycle Task |
            | priority | medium         |
            | status   | pending        |
        Then the task should be created successfully

        # Update
        When I update the task with the following data:
            | field       | value               |
            | title       | Updated Task        |
            | priority    | high                |
            | status      | in_progress         |
            | description | Added description   |
        Then the task should be updated successfully

        # Complete
        When I mark the task as completed
        Then the task should have status "completed"

        # Delete
        When I delete the task
        Then the task should be deleted successfully
