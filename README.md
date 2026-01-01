# Todo In-Memory Python Console App

A simple in-memory Python console application that demonstrates core todo management features. This MVP showcases spec-driven development principles for hackathon judges and Python developers learning this methodology.

## Setup

1. Make sure you have Python 3.13+ and UV installed
2. Create a virtual environment: `uv venv`
3. Activate the virtual environment: `source .venv/bin/activate` (Linux/Mac) or `source .venv/Scripts/activate` (Windows)
4. Run the application: `python src/main.py`

## Features

- Add tasks with title and description, auto-assigning unique IDs
- Delete tasks by ID with error handling
- Update task title, description, or status by ID
- View task list with status indicators ([ ] for incomplete, [x] for complete)
- Mark tasks as complete/incomplete by ID
- Menu-driven console interface

## Usage Demo

When you run the application, you'll see a menu with the following options:
1. Add Task
2. View Tasks
3. Update Task
4. Mark Task Complete
5. Delete Task
6. Exit

Follow the prompts to manage your todo list. The application runs entirely in memory and does not persist data between sessions.