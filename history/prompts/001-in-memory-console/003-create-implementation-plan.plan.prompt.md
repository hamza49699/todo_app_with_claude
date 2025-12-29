---
id: 003
title: Create Implementation Plan
stage: plan
date: 2025-12-30
surface: agent
model: claude-sonnet-4-5-20250929
feature: 001-in-memory-console
branch: 001-in-memory-console
user: Hamza Javed
command: /sp.plan
labels: ["plan", "architecture", "design", "phase-1"]
links:
  spec: specs/001-in-memory-console/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/001-in-memory-console/plan.md
tests:
  - Architecture design validation against constitution
---

## Prompt

You are an expert Python developer following spec-driven development with clean architecture principles.

We are in Phase 1 of building a command-line Todo application. The full specification is provided below. Your task right now is ONLY to create a detailed implementation plan — do NOT write any code yet.

### Full Specification for Phase 1: In-Memory Console Todo App

Objective: Build a basic interactive command-line todo application that stores tasks entirely in memory (data lost on exit).

Core Requirements:
- Support 5 main operations: Add task, List tasks, Update task, Delete task, Toggle complete status
- Tasks have: auto-incrementing integer ID, title (required string), description (optional string), complete (boolean, default False)
- Interactive console loop using input() and print(), continues until user types 'exit' or 'quit'
- Clear, user-friendly prompts and output
- Show tasks with status indicators: [ ] for incomplete, [x] for complete
- Proper error handling (e.g., invalid ID, missing title, non-existent task)

Constraints:
- In-memory storage only (e.g., list of dicts or custom Task objects)
- Python 3.13+ using ONLY the standard library (no external packages)
- Simple project structure: /src containing main.py and any supporting modules
- Code must be clean, modular, readable, and Pythonic
- Easily extensible for future phases (e.g., persistence, AI features)
- No persistence, no GUI/web, no search/priority/due dates, no tests in this phase

Success Criteria:
- Runs interactively without crashing
- All CRUD + toggle operations work correctly
- Clean output formatting
- Good error messages

### Your Task: Create a Detailed Implementation Plan

Produce a clear, step-by-step plan that includes:

1. Project structure and file layout (what files/modules will exist and their responsibility)
2. Data model design
3. Storage approach
4. High-level architecture
5. Breakdown of each command/feature
6. User interface flow
7. Any helper functions or utilities needed
8. Execution entry point

## Response snapshot

Created comprehensive 400+ line implementation plan for Phase 1 in-memory console todo app at `specs/001-in-memory-console/plan.md`.

**Architecture Summary**:

**4-Layer Architecture**:
1. **Data Model Layer** (models.py): Task dataclass with id, title, description, status
2. **Storage Layer** (storage.py): TaskStorage class managing in-memory list + ID generation
3. **Business Logic Layer** (operations.py): CRUD functions with validation (create_task, list_tasks, update_task, delete_task, toggle_task_status)
4. **UI Layer** (main.py): CLI loop, menu, input handlers, display formatting

**Key Design Decisions**:

1. **Dataclass over dict**: Type safety, IDE support, extensibility, built-in features
2. **Separate TaskStorage class**: Encapsulates ID generation, provides clear interface, easy to swap for persistence
3. **Operations layer**: Pure business logic, reusable, testable, no UI coupling
4. **Three-tier error handling**: Input validation (main.py), business rules (operations.py), storage operations (storage.py)

**Constitution Compliance**: ✅ All 7 principles verified
- Python 3.13+, stdlib only
- Modular: 4 separate modules with clear responsibilities
- In-memory list with auto-increment IDs from 1
- Console-only with input()/print()
- PEP 8, docstrings, graceful errors
- Designed for future testing
- YAGNI - minimal viable implementation

**Implementation Details**:

**models.py** (30 lines):
- `@dataclass Task` with id, title, description="", status="incomplete"
- Helper methods: `is_complete()`, `display_status()` returns "[ ]" or "[x]"

**storage.py** (100 lines):
- `TaskStorage` class with private `_tasks: List[Task]` and `_next_id: int`
- Methods: `add()`, `get()`, `get_all()`, `update(**fields)`, `remove()`, `count()`
- Returns Task, Optional[Task], bool, or List[Task]
- ID auto-assignment, no reuse after delete

**operations.py** (120 lines):
- Module-level `_storage` singleton
- Functions: `create_task()`, `list_tasks()`, `get_task()`, `update_task()`, `delete_task()`, `toggle_task_status()`, `task_count()`
- Input validation: strip whitespace, reject empty titles, validate status values
- Raises ValueError for validation errors (caught by UI)

**main.py** (200+ lines):
- `main()` loop: display_menu → handle choice → repeat until exit
- Helper functions: `get_int_input()`, `get_string_input()` with cancel support
- Display functions: `display_menu()`, `display_tasks()` with table formatting
- Handlers: `handle_create()`, `handle_list()`, `handle_update()`, `handle_delete()`, `handle_toggle()`
- Error symbols: ❌ errors, ✅ success, 📝 info, 📋 lists, 👋 goodbye
- Graceful exit: Ctrl+C caught, goodbye message, data loss warning

**User Flows**:
- Create: title (required) → description (optional) → confirm
- List: display table with ID, status, title, description (truncated if >40 chars)
- Update: ID → show current → new title/desc/status → confirm
- Delete: ID → show task → confirm (yes/no) → delete
- Toggle: ID → flip status → confirm

**Input Validation**:
- Menu: 1-6 only, invalid → re-prompt
- Task ID: numeric, cancel support, invalid → "Please enter valid number"
- Title: required, strip whitespace, empty → reject
- Description: optional, strip whitespace, blank → empty string
- Status: "complete" or "incomplete" only, invalid → ValueError

**Testing Strategy** (Manual Phase 1):
- 6 test categories documented
- 25+ test scenarios defined
- Maps to acceptance scenarios in spec.md
- To be detailed in tasks.md

**Future Extensibility**:
- Phase 2 (Persistence): Swap TaskStorage → file-based, no other changes needed
- Phase 3 (Features): Add fields to Task, extend operations, add menu options
- Phase 2 (Testing): Unit tests for each module, integration tests

**Risks & Mitigations**:
1. ID collision → by design, never reuse (acceptable for Phase 1)
2. Large lists → linear search OK for <100 tasks (spec requires 20)
3. Status confusion → dedicated toggle option (5) + update option (3)
4. Data loss surprise → explicit warnings in exit message and README

## Outcome

- ✅ Impact: Complete architectural blueprint ready for implementation, zero code written (plan-only phase)
- 🧪 Tests: Constitution compliance verified (7/7 principles), all design decisions justified
- 📁 Files: Created plan.md (400+ lines with detailed module designs)
- 🔁 Next prompts: Run `/sp.tasks` to break plan into testable implementation tasks
- 🧠 Reflection: Architecture achieves clean separation of concerns with 4 distinct layers, each module has single responsibility, designed for extensibility without over-engineering

## Evaluation notes (flywheel)

- Failure modes observed: None - plan creation successful
- Graders run and results (PASS/FAIL): Constitution check PASS (7/7 principles)
- Prompt variant (if applicable): detailed-implementation-plan-v1
- Next experiment (smallest change to try): Generate tasks.md with testable task breakdown following plan structure
