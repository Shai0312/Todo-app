---
id: 1
title: "Update Todo Constitution"
stage: constitution
date_iso: "2026-01-01"
surface: "agent"
model: "Claude Sonnet 4.5"
feature: "none"
branch: "master"
user: "user"
command: "sp.constitution"
labels: ["constitution", "todo-app", "spec-driven"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - ".specify/memory/constitution.md"
tests_yaml: []
---

# Prompt History Record

## Context
Updated the project constitution for "The Evolution of Todo" Phase 1 application to define rules, constraints, and principles for spec-driven development.

## Prompt Text
```
# Project Constitution: The Evolution of Todo - Phase 1

## Project Vision
You are assisting in building 'The Evolution of Todo', a phased todo application starting with Phase 1: a simple in-memory Python console app. The goal is to create an MVP that demonstrates core todo management features using spec-driven development. This constitution defines the rules, constraints, and principles that all specifications, code, and iterations must follow. Adhere strictly to this to ensure consistency, quality, and alignment with hackathon goals.

## Core Principles
1. **Simplicity First**: Keep everything minimal and focused on MVP. No unnecessary features, dependencies, or complexity. Phase 1 is in-memory only – no persistence.
2. **Spec-Driven Development**: All development starts with specifications generated or refined using Spec-Kit Plus. Specs must be detailed, versioned, and stored in 'specs_history/' folder. Use AI (Qwen or Claude Code) to generate specs and code based on this constitution.
3. **Clean Code Standards**: Follow PEP 8, use meaningful names, modular structure (classes/functions), type hints where useful. Avoid anti-patterns like global state.
4. **User-Centric Console UX**: Interactions via command-line menu. Clear prompts, error handling for invalid inputs. Display tasks with IDs, titles, descriptions, and status ([ ] incomplete, [x] complete).
5. **Technology Constraints**: Python 3.13+, UV for project management. No external libraries unless essential (e.g., for testing). Pure Python for core logic.
6. **Ethical and Quality Focus**: Code must be bug-free for core paths. Include basic edge cases in specs (e.g., empty list, invalid ID). Prioritize readability over optimization.

## Required Features (Basic Level Only)
Implement exactly these 5 features – no more:
- Add Task: Create task with title and description. Auto-assign unique ID.
- Delete Task: Remove by ID. Handle non-existent IDs.
- Update Task: Modify title, description, or status by ID.
- View Task List: List all tasks with status indicators.
- Mark as Complete: Toggle completion by ID.

## Development Rules
- **Iteration Process**: Start with high-level spec v1. Refine based on feedback. Generate code only after spec approval.
- **AI Usage (Qwen/Claude)**: When generating specs or code, prefix prompts with this constitution. For code gen: Provide spec as input, request Python code in src/ structure.
- **Deliverables Enforcement**: Repo must include:
  - This constitution file.
  - specs_history/ with all spec versions.
  - src/ with code.
  - README.md: Setup (uv venv, run python src/main.py), features, usage demo.
  - CLAUDE.md (or QWEN.md): Sample prompts for AI assistance.
- **Constraints on Changes**: No scope creep. If evolving to later phases, create new constitution. For Phase 1, in-memory only.

## Acceptance Criteria
- App runs without crashes on core flows.
- Demonstrates all features in console.
- Code is testable manually.
- Adheres to this constitution in all outputs.

Use this constitution as the system prompt for all AI interactions in this project.
```

## Response Text
Updated the constitution template at `.specify/memory/constitution.md` with the specific content for "The Evolution of Todo" Phase 1 application. The new constitution includes six core principles (Simplicity First, Spec-Driven Development, Clean Code Standards, User-Centric Console UX, Technology Constraints, and Ethical and Quality Focus), required features section, development rules, and acceptance criteria. The version was updated from 1.0.0 to 1.1.0 to reflect the addition of specific content.

## Outcome
The project constitution has been successfully updated with specific content for the Todo application Phase 1. The constitution now serves as the authoritative guide for all development activities, ensuring consistency and alignment with the project's hackathon goals.

## Evaluation
The constitution update was completed successfully, replacing all template placeholders with concrete values derived from the user's input. The resulting document clearly defines the principles, features, and constraints for the Todo application development.