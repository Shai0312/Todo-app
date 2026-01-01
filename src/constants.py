"""
Constants for the Todo In-Memory Python Console App.

This module defines constants used throughout the application.
"""

# Application name and version
APP_NAME = "Todo List Application"
APP_VERSION = "1.0.0"

# Menu options
MENU_OPTIONS = {
    '1': 'Add Task',
    '2': 'View Tasks',
    '3': 'Update Task',
    '4': 'Mark Task Complete',
    '5': 'Delete Task',
    '6': 'Exit'
}

# Status indicators
STATUS_COMPLETE = "[x]"
STATUS_INCOMPLETE = "[ ]"

# Error messages
ERROR_INVALID_ID = "Error: Please enter a valid task ID (number)."
ERROR_TASK_NOT_FOUND = "Error: Task with ID {} not found."
ERROR_EMPTY_TITLE = "Error: Task title cannot be empty."

# Confirmation messages
CONFIRM_DELETE = "Are you sure you want to delete task '{}'? (y/N): "