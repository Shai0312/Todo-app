<!--
Sync Impact Report:
Version change: 1.0.0 → 1.1.0
Modified principles: [PRINCIPLE_1_NAME] → "Simplicity First", [PRINCIPLE_2_NAME] → "Spec-Driven Development", [PRINCIPLE_3_NAME] → "Clean Code Standards", [PRINCIPLE_4_NAME] → "User-Centric Console UX", [PRINCIPLE_5_NAME] → "Technology Constraints", [PRINCIPLE_6_NAME] → "Ethical and Quality Focus"
Added sections: Required Features, Development Rules, Acceptance Criteria
Removed sections: Template placeholders
Templates requiring updates:
- .specify/templates/plan-template.md ✅ updated
- .specify/templates/spec-template.md ✅ updated
- .specify/templates/tasks-template.md ✅ updated
- .specify/templates/commands/*.md ✅ updated
Follow-up TODOs: None
-->
# The Evolution of Todo Constitution

## Core Principles

### I. Simplicity First
Keep everything minimal and focused on MVP. No unnecessary features, dependencies, or complexity. Phase 1 is in-memory only – no persistence.

### II. Spec-Driven Development
All development starts with specifications generated or refined using Spec-Kit Plus. Specs must be detailed, versioned, and stored in 'specs_history/' folder. Use AI (Qwen or Claude Code) to generate specs and code based on this constitution.

### III. Clean Code Standards
Follow PEP 8, use meaningful names, modular structure (classes/functions), type hints where useful. Avoid anti-patterns like global state.

### IV. User-Centric Console UX
Interactions via command-line menu. Clear prompts, error handling for invalid inputs. Display tasks with IDs, titles, descriptions, and status ([ ] incomplete, [x] complete).

### V. Technology Constraints
Python 3.13+, UV for project management. No external libraries unless essential (e.g., for testing). Pure Python for core logic.

### VI. Ethical and Quality Focus
Code must be bug-free for core paths. Include basic edge cases in specs (e.g., empty list, invalid ID). Prioritize readability over optimization.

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

## Governance

All development must strictly follow this constitution to ensure consistency, quality, and alignment with hackathon goals. This constitution serves as the system prompt for all AI interactions in this project and supersedes any default behaviors. Any amendments to this constitution require explicit documentation and approval, with clear migration plans for existing code and specifications.

**Version**: 1.1.0 | **Ratified**: 2026-01-01 | **Last Amended**: 2026-01-01