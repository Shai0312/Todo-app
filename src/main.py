"""
Main application module for the Todo In-Memory Python Console App.

This module implements the console interface and main application logic.
"""

from typing import Optional
from todo_list import TodoList
from constants import (
    APP_NAME,
    MENU_OPTIONS,
    STATUS_COMPLETE,
    STATUS_INCOMPLETE,
    ERROR_INVALID_ID,
    ERROR_TASK_NOT_FOUND,
    ERROR_EMPTY_TITLE,
    CONFIRM_DELETE
)


class TodoApp:
    """
    Main application class that handles the console interface and user interactions.
    """

    def __init__(self):
        """
        Initialize the TodoApp with a TodoList instance.
        """
        self.todo_list = TodoList()
        self.running = True

    def display_menu(self):
        """
        Display the main menu options to the user.
        """
        print("\n" + "="*40)
        print("Todo List Application")
        print("="*40)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Mark Task Complete")
        print("5. Delete Task")
        print("6. Exit")
        print("="*40)

    def get_user_choice(self) -> str:
        """
        Get and validate the user's menu choice.

        Returns:
            str: The user's menu choice
        """
        while True:
            choice = input("Enter your choice (1-6): ").strip()
            if choice in ['1', '2', '3', '4', '5', '6']:
                return choice
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")

    def add_task(self):
        """
        Handle adding a new task.
        """
        print("\n--- Add New Task ---")
        title = input("Enter task title: ").strip()

        if not title:
            print(ERROR_EMPTY_TITLE)
            return

        description = input("Enter task description (optional): ").strip()
        task = self.todo_list.add_task(title, description)
        print(f"Task added successfully with ID {task.id}")

    def view_tasks(self):
        """
        Handle viewing all tasks.
        """
        print("\n--- Task List ---")
        tasks = self.todo_list.get_all_tasks()

        if not tasks:
            print("No tasks in the list.")
            return

        for task in tasks:
            print(task)

    def update_task(self):
        """
        Handle updating an existing task.
        """
        print("\n--- Update Task ---")
        try:
            task_id = int(input("Enter task ID to update: "))
        except ValueError:
            print("Error: Please enter a valid task ID (number).")
            return

        task = self.todo_list.get_task(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found.")
            return

        print(f"Current task: {task}")
        print("\nWhat would you like to update?")
        print("1. Title")
        print("2. Description")
        print("3. Both Title and Description")

        choice = input("Enter your choice (1-3): ").strip()

        updates = {}
        if choice == '1':
            new_title = input("Enter new title: ").strip()
            if new_title:
                updates['title'] = new_title
            else:
                print("Error: Title cannot be empty.")
                return
        elif choice == '2':
            new_description = input("Enter new description: ").strip()
            updates['description'] = new_description
        elif choice == '3':
            new_title = input("Enter new title: ").strip()
            if new_title:
                updates['title'] = new_title
            else:
                print("Error: Title cannot be empty.")
                return
            new_description = input("Enter new description: ").strip()
            updates['description'] = new_description
        else:
            print("Invalid choice.")
            return

        if self.todo_list.update_task(task_id, **updates):
            print("Task updated successfully.")
        else:
            print("Error: Failed to update task.")

    def mark_task_complete(self):
        """
        Handle marking a task as complete/incomplete.
        """
        print("\n--- Mark Task Complete ---")
        try:
            task_id = int(input("Enter task ID to mark: "))
        except ValueError:
            print("Error: Please enter a valid task ID (number).")
            return

        task = self.todo_list.get_task(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found.")
            return

        if self.todo_list.mark_complete(task_id):
            status = "completed" if task.completed else "incomplete"
            print(f"Task marked as {status}.")
        else:
            print("Error: Failed to update task status.")

    def delete_task(self):
        """
        Handle deleting a task.
        """
        print("\n--- Delete Task ---")
        try:
            task_id = int(input("Enter task ID to delete: "))
        except ValueError:
            print("Error: Please enter a valid task ID (number).")
            return

        task = self.todo_list.get_task(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found.")
            return

        confirm = input(f"Are you sure you want to delete task '{task.title}'? (y/N): ").strip().lower()
        if confirm in ['y', 'yes']:
            if self.todo_list.delete_task(task_id):
                print("Task deleted successfully.")
            else:
                print("Error: Failed to delete task.")
        else:
            print("Task deletion cancelled.")

    def run(self):
        """
        Run the main application loop.
        """
        print("Welcome to the Todo List Application!")

        while self.running:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == '1':
                self.add_task()
            elif choice == '2':
                self.view_tasks()
            elif choice == '3':
                self.update_task()
            elif choice == '4':
                self.mark_task_complete()
            elif choice == '5':
                self.delete_task()
            elif choice == '6':
                print("Thank you for using the Todo List Application. Goodbye!")
                self.running = False

    def exit_app(self):
        """
        Exit the application.
        """
        self.running = False


def main():
    """
    Main function to start the Todo application.
    """
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()