# Implementation Plan: Todo In-Memory Python Console App

## Architecture Overview

### Core Components
- **Task Class** (in `src/task.py`): Represents a single todo item with attributes - id (int), title (str), description (str), completed (bool). Include `__str__` or `__repr__` for pretty printing.
- **TodoList Class** (in `src/todo_list.py`): Manages the collection of tasks. Holds a list or dict of Task objects. Provides methods: `add_task()`, `delete_task(id)`, `update_task(id, **updates)`, `mark_complete(id)`, `get_all_tasks()`, `get_task(id)`.
- **Main Application** (in `src/main.py`): Console interface with menu-driven interactions, user input validation, and error handling.

## Development Approach
- Strictly spec-driven: Refine specifications first using Spec-Kit Plus and Qwen/Claude before any coding.
- Iterative: Implement one feature at a time, test manually, commit.
- Use UV for virtual environment and project management.
- AI-assisted: Feed refined specs + constitution to Qwen for code generation per module.

## Quality Validation Checklist
- All 5 core features work without crashes.
- Proper error messages for invalid ID, empty inputs, etc.
- Task list displays with clear status indicators ([ ] / [x]).
- Code follows PEP 8, uses type hints where beneficial.
- No global variables; encapsulation via classes.
- Manual demo covers add → update → mark complete → view → delete.

## Technology Stack
- Python 3.13+
- UV for project management
- Pure built-in libraries (no external dependencies)
- Tradeoff: No dependencies vs fancier UI; pure keeps it lightweight and constraint-compliant.

## Implementation Phases

### Phase 1: Core Data Model
- [ ] Create `src/task.py` with Task class
  - [ ] Define attributes: id (int), title (str), description (str), completed (bool)
  - [ ] Implement `__str__` method for display formatting
  - [ ] Add type hints
  - [ ] Include basic validation

### Phase 2: Task Management System
- [ ] Create `src/todo_list.py` with TodoList class
  - [ ] Implement internal storage (list/dict of Task objects)
  - [ ] `add_task(title, description)` method with auto-ID assignment
  - [ ] `delete_task(id)` method with error handling
  - [ ] `update_task(id, **updates)` method with validation
  - [ ] `mark_complete(id)` method to toggle completion status
  - [ ] `get_all_tasks()` method for viewing
  - [ ] `get_task(id)` method for single task retrieval
  - [ ] Error handling for invalid IDs

### Phase 3: User Interface
- [ ] Create `src/main.py` with console interface
  - [ ] Implement main menu loop
  - [ ] Menu options: Add, Delete, Update, View, Mark Complete, Exit
  - [ ] Input validation and error handling
  - [ ] Formatted display of tasks with status indicators
  - [ ] Proper exit handling

### Phase 4: Integration and Testing
- [ ] Integrate all components
- [ ] Manual validation of all features
- [ ] Error handling verification
- [ ] Code cleanup and documentation
- [ ] Final testing of complete workflow

## Testing Strategy
### Manual validation based on success criteria:
- [ ] Add: Create multiple tasks → verify they appear in view with correct details and [ ] status.
- [ ] View: Empty list message + formatted list when tasks exist.
- [ ] Update: Change title/description → verify changes reflect.
- [ ] Mark Complete: Toggle status → verify [x] and back to [ ].
- [ ] Delete: Remove task → verify it's gone and IDs remain consistent.

### Edge cases:
- [ ] Invalid ID (not found) → friendly error.
- [ ] Empty title/description → allow or prompt again (allow empty desc, require title).
- [ ] Exit gracefully on 'quit' option.
- [ ] Run full demo loop without exceptions.

## Technical Details
- Use iterative spec-driven workflow: Start with current spec → refine if needed → generate code per module using Qwen.
- Strictly follow Constitution: Clean code, no external deps, in-memory only.
- Organize development in clear phases:
  1. Core Data Model (create classes as sketched)
  2. Task Management System (implement business logic)
  3. User Interface (create console interface)
  4. Testing & Integration (manual tests, validation)

## Risk Mitigation
- [ ] Implement error handling early in each component
- [ ] Test each feature incrementally before moving to the next
- [ ] Maintain clean separation of concerns between components
- [ ] Follow PEP 8 standards throughout development
- [ ] Validate all user inputs to prevent crashes