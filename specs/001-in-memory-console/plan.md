# Implementation Plan: In-Memory Console Todo App

**Branch**: `001-in-memory-console` | **Date**: 2025-12-30 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-in-memory-console/spec.md`

## Summary

Build an interactive command-line todo application with in-memory storage supporting 5 core operations: Create, List, Update, Delete, and Exit. The architecture follows clean separation of concerns with distinct layers for data models, storage management, business operations, and user interface. All code uses Python 3.13+ standard library only, organized under `/src` for maintainability and future extensibility.

**Technical Approach**: Implement a layered architecture where `models.py` defines the Task dataclass, `storage.py` manages in-memory task collection with ID generation, `operations.py` provides CRUD business logic, and `main.py` orchestrates the interactive CLI loop with input validation and error handling.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: Python standard library only (dataclasses, typing)
**Storage**: In-memory list of Task objects with auto-incrementing integer IDs
**Testing**: Manual testing in Phase 1 (designed for unit testing in Phase 2)
**Target Platform**: Cross-platform console (Windows, macOS, Linux)
**Project Type**: Single console application
**Performance Goals**: Instant response (<100ms) for all operations with up to 100 tasks
**Constraints**: No persistence (data lost on exit), console-only interface, stdlib only
**Scale/Scope**: Single-user, single-session, 5 core operations, ~4 Python modules

## Constitution Check

✅ **Python-First, Standard Library Focus**: Using Python 3.13+, zero external dependencies
✅ **Modular Architecture**: Clear separation into models, storage, operations, main
✅ **In-Memory Storage**: List-based storage with auto-increment IDs starting from 1
✅ **Console Interface Only**: Pure input()/print() interaction, no GUI
✅ **Code Quality Standards**: PEP 8, docstrings, clear naming, graceful error handling
✅ **Testing Mindset**: Designed for testability with pure functions and clear interfaces
✅ **Simplicity and YAGNI**: Minimal viable implementation, no premature abstraction

**No violations** - Architecture fully compliant with constitution principles.

## Project Structure

### Documentation (this feature)

```text
specs/001-in-memory-console/
├── spec.md              # Feature specification (created)
├── plan.md              # This file - implementation plan
├── checklists/
│   └── requirements.md  # Spec quality checklist (passed)
└── tasks.md             # Testable tasks breakdown (next phase)
```

### Source Code (repository root)

```text
src/
├── __init__.py          # Empty init for package structure
├── main.py              # Entry point, CLI loop, menu display
├── models.py            # Task dataclass definition
├── storage.py           # In-memory storage manager with ID generation
└── operations.py        # CRUD business logic functions

pyproject.toml           # UV project configuration
README.md                # Setup and usage instructions
```

**Structure Decision**: Single project structure (Option 1) selected because this is a standalone console application with no frontend/backend split or mobile components. All source code lives under `/src` with clear module responsibilities following the constitution's modular architecture principle.

## Architecture Design

### Layered Architecture Overview

```
┌─────────────────────────────────────────┐
│         User Interface Layer            │
│         (main.py)                       │
│  - CLI loop                             │
│  - Menu display                         │
│  - Input capture & validation           │
│  - Output formatting                    │
└────────────────┬────────────────────────┘
                 │ calls
┌────────────────▼────────────────────────┐
│      Business Logic Layer               │
│      (operations.py)                    │
│  - create_task(title, desc)             │
│  - list_tasks() -> List[Task]           │
│  - update_task(id, title, desc, status) │
│  - delete_task(id)                      │
│  - toggle_task_status(id)               │
└────────────────┬────────────────────────┘
                 │ uses
┌────────────────▼────────────────────────┐
│      Storage Layer                      │
│      (storage.py)                       │
│  - TaskStorage class                    │
│    - add(task) -> Task                  │
│    - get(id) -> Task | None             │
│    - get_all() -> List[Task]            │
│    - update(id, **fields) -> bool       │
│    - remove(id) -> bool                 │
│    - next_id() -> int                   │
└────────────────┬────────────────────────┘
                 │ stores
┌────────────────▼────────────────────────┐
│      Data Model Layer                   │
│      (models.py)                        │
│  - Task dataclass                       │
│    - id: int                            │
│    - title: str                         │
│    - description: str                   │
│    - status: str                        │
└─────────────────────────────────────────┘
```

### Design Rationale

**Why dataclass over dict?**
- Type safety and IDE autocomplete
- Immutability where needed (frozen ID field)
- Built-in `__repr__` and `__eq__` for debugging
- Clear contract for Task structure
- Easier to extend with methods in future phases
- Better for future unit testing

**Why separate storage layer?**
- Encapsulates ID generation logic
- Single source of truth for task collection
- Easy to swap in-memory list for file/DB in Phase 2
- Clear interface for CRUD operations
- Testable in isolation

**Why operations layer?**
- Business logic separate from UI concerns
- Reusable functions for future CLI enhancements or API
- Easier to test without UI interaction
- Validates business rules (e.g., title required)
- Handles TaskStorage errors gracefully

## Detailed Module Design

### 1. models.py - Data Model

**Purpose**: Define the Task entity structure

**Implementation**:

```python
from dataclasses import dataclass

@dataclass
class Task:
    """
    Represents a single todo task.

    Attributes:
        id: Unique identifier (auto-assigned, immutable)
        title: Brief task description (required)
        description: Optional detailed information
        status: Completion state ('incomplete' or 'complete')
    """
    id: int
    title: str
    description: str = ""
    status: str = "incomplete"

    def is_complete(self) -> bool:
        """Check if task is marked complete."""
        return self.status == "complete"

    def display_status(self) -> str:
        """Return visual status indicator."""
        return "[x]" if self.is_complete() else "[ ]"
```

**Design Notes**:
- Using `@dataclass` for clean syntax and automatic `__init__`, `__repr__`
- Default values for `description` (empty string) and `status` ("incomplete")
- Helper methods `is_complete()` and `display_status()` for UI formatting
- ID field has no default - must be provided by storage layer
- Status validation happens in operations layer, not model

### 2. storage.py - In-Memory Storage Manager

**Purpose**: Manage task collection and ID generation

**Implementation**:

```python
from typing import List, Optional
from models import Task

class TaskStorage:
    """
    In-memory storage for tasks with auto-incrementing IDs.

    All data is lost when the application exits.
    """

    def __init__(self):
        """Initialize empty task list and ID counter."""
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add(self, title: str, description: str = "") -> Task:
        """
        Create and store a new task with auto-assigned ID.

        Args:
            title: Task title (required)
            description: Optional task description

        Returns:
            The newly created Task object
        """
        task = Task(
            id=self._next_id,
            title=title,
            description=description,
            status="incomplete"
        )
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by ID.

        Args:
            task_id: The task ID to lookup

        Returns:
            Task object if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def get_all(self) -> List[Task]:
        """
        Retrieve all tasks.

        Returns:
            List of all Task objects (may be empty)
        """
        return self._tasks.copy()  # Return copy to prevent external modification

    def update(self, task_id: int, **fields) -> bool:
        """
        Update specific fields of a task.

        Args:
            task_id: The task ID to update
            **fields: Keyword arguments for fields to update
                     (title, description, status)

        Returns:
            True if task was found and updated, False otherwise
        """
        task = self.get(task_id)
        if task is None:
            return False

        # Update only provided fields
        if 'title' in fields:
            task.title = fields['title']
        if 'description' in fields:
            task.description = fields['description']
        if 'status' in fields:
            task.status = fields['status']

        return True

    def remove(self, task_id: int) -> bool:
        """
        Delete a task by ID.

        Args:
            task_id: The task ID to delete

        Returns:
            True if task was found and deleted, False otherwise
        """
        task = self.get(task_id)
        if task is None:
            return False

        self._tasks.remove(task)
        return True

    def count(self) -> int:
        """Return total number of tasks."""
        return len(self._tasks)
```

**Design Notes**:
- Private `_tasks` list and `_next_id` counter (implementation details)
- `add()` handles ID assignment - callers don't manage IDs
- `get_all()` returns a copy to prevent external list modification
- `update()` uses `**fields` pattern for flexible partial updates
- All methods return clear success/failure signals (Task, bool, or None)
- `count()` utility for UI display ("0 tasks", "5 tasks")

### 3. operations.py - Business Logic

**Purpose**: Provide high-level CRUD operations with validation

**Implementation**:

```python
from typing import List, Optional
from models import Task
from storage import TaskStorage

# Module-level storage instance (singleton pattern for Phase 1)
_storage = TaskStorage()

def create_task(title: str, description: str = "") -> Task:
    """
    Create a new task with validation.

    Args:
        title: Task title (required, non-empty)
        description: Optional task description

    Returns:
        The newly created Task

    Raises:
        ValueError: If title is empty or whitespace-only
    """
    title = title.strip()
    if not title:
        raise ValueError("Task title cannot be empty")

    description = description.strip()
    return _storage.add(title, description)

def list_tasks() -> List[Task]:
    """
    Get all tasks.

    Returns:
        List of all Task objects (may be empty)
    """
    return _storage.get_all()

def get_task(task_id: int) -> Optional[Task]:
    """
    Retrieve a specific task by ID.

    Args:
        task_id: The task ID

    Returns:
        Task if found, None otherwise
    """
    return _storage.get(task_id)

def update_task(
    task_id: int,
    title: Optional[str] = None,
    description: Optional[str] = None,
    status: Optional[str] = None
) -> bool:
    """
    Update one or more fields of a task.

    Args:
        task_id: The task ID to update
        title: New title (if provided)
        description: New description (if provided)
        status: New status (if provided, must be 'complete' or 'incomplete')

    Returns:
        True if task was updated, False if task not found

    Raises:
        ValueError: If title is empty or status is invalid
    """
    # Validate inputs
    if title is not None:
        title = title.strip()
        if not title:
            raise ValueError("Task title cannot be empty")

    if status is not None:
        if status not in ("complete", "incomplete"):
            raise ValueError("Status must be 'complete' or 'incomplete'")

    # Build update dict (only non-None values)
    updates = {}
    if title is not None:
        updates['title'] = title
    if description is not None:
        updates['description'] = description.strip()
    if status is not None:
        updates['status'] = status

    return _storage.update(task_id, **updates)

def delete_task(task_id: int) -> bool:
    """
    Delete a task.

    Args:
        task_id: The task ID to delete

    Returns:
        True if deleted, False if task not found
    """
    return _storage.remove(task_id)

def toggle_task_status(task_id: int) -> bool:
    """
    Toggle task completion status (incomplete <-> complete).

    Args:
        task_id: The task ID to toggle

    Returns:
        True if toggled, False if task not found
    """
    task = _storage.get(task_id)
    if task is None:
        return False

    new_status = "complete" if task.status == "incomplete" else "incomplete"
    return _storage.update(task_id, status=new_status)

def task_count() -> int:
    """Return total number of tasks."""
    return _storage.count()
```

**Design Notes**:
- Module-level `_storage` singleton for Phase 1 simplicity
- All string inputs are `.strip()`-ed to remove accidental whitespace
- `create_task()` and `update_task()` validate title not empty
- `update_task()` validates status values ("complete" or "incomplete")
- `update_task()` allows partial updates (only update provided fields)
- Raises `ValueError` for validation failures (caught by main.py)
- Returns `bool` for success/failure on update/delete operations
- `toggle_task_status()` convenience function for status flipping

### 4. main.py - CLI Interface

**Purpose**: Interactive console loop, menu display, input handling

**Implementation Structure**:

```python
from typing import Optional
import operations

def display_menu():
    """Display main menu options."""
    print("\n" + "="*50)
    print("         TODO APP - MAIN MENU")
    print("="*50)
    print("1. Create Task")
    print("2. List Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Toggle Task Status")
    print("6. Exit")
    print("="*50)

def display_tasks(tasks):
    """Display all tasks in formatted table."""
    if not tasks:
        print("\n📝 No tasks yet. Create one to get started!")
        return

    print(f"\n📋 You have {len(tasks)} task(s):\n")
    print(f"{'ID':<5} {'Status':<8} {'Title':<30} {'Description'}")
    print("-" * 80)

    for task in tasks:
        desc = task.description[:40] + "..." if len(task.description) > 40 else task.description
        print(f"{task.id:<5} {task.display_status():<8} {task.title:<30} {desc}")

def get_int_input(prompt: str) -> Optional[int]:
    """
    Prompt for integer input with validation.

    Returns:
        Integer value or None if user cancels
    """
    while True:
        user_input = input(prompt).strip()
        if user_input.lower() in ('cancel', 'back', ''):
            return None
        try:
            return int(user_input)
        except ValueError:
            print("❌ Please enter a valid number (or 'cancel' to go back)")

def get_string_input(prompt: str, required: bool = False) -> Optional[str]:
    """
    Prompt for string input with optional requirement.

    Args:
        prompt: The prompt message
        required: If True, empty input is rejected

    Returns:
        String value or None if user cancels
    """
    while True:
        user_input = input(prompt).strip()
        if user_input.lower() in ('cancel', 'back'):
            return None
        if required and not user_input:
            print("❌ This field is required")
            continue
        return user_input

def handle_create():
    """Handle create task flow."""
    print("\n--- Create New Task ---")

    title = get_string_input("Title (required): ", required=True)
    if title is None:
        print("❌ Task creation cancelled")
        return

    description = get_string_input("Description (optional, press Enter to skip): ")
    if description is None:
        description = ""

    try:
        task = operations.create_task(title, description)
        print(f"✅ Task created successfully! (ID: {task.id})")
    except ValueError as e:
        print(f"❌ Error: {e}")

def handle_list():
    """Handle list tasks flow."""
    print("\n--- All Tasks ---")
    tasks = operations.list_tasks()
    display_tasks(tasks)

def handle_update():
    """Handle update task flow."""
    print("\n--- Update Task ---")

    task_id = get_int_input("Enter task ID to update: ")
    if task_id is None:
        print("❌ Update cancelled")
        return

    # Check if task exists
    task = operations.get_task(task_id)
    if task is None:
        print(f"❌ Task ID {task_id} not found")
        return

    # Show current task
    print(f"\nCurrent task: {task.display_status()} {task.title}")
    if task.description:
        print(f"Description: {task.description}")

    print("\nLeave fields blank to keep current values:")

    new_title = get_string_input(f"New title (current: '{task.title}'): ")
    new_desc = get_string_input(f"New description (current: '{task.description}'): ")

    print("\nUpdate status?")
    print("1. Keep current")
    print("2. Mark complete")
    print("3. Mark incomplete")
    status_choice = get_string_input("Choice (1-3): ")

    new_status = None
    if status_choice == "2":
        new_status = "complete"
    elif status_choice == "3":
        new_status = "incomplete"

    try:
        success = operations.update_task(task_id, new_title, new_desc, new_status)
        if success:
            print("✅ Task updated successfully!")
        else:
            print(f"❌ Task ID {task_id} not found")
    except ValueError as e:
        print(f"❌ Error: {e}")

def handle_delete():
    """Handle delete task flow."""
    print("\n--- Delete Task ---")

    task_id = get_int_input("Enter task ID to delete: ")
    if task_id is None:
        print("❌ Delete cancelled")
        return

    # Check if task exists and show it
    task = operations.get_task(task_id)
    if task is None:
        print(f"❌ Task ID {task_id} not found")
        return

    print(f"\nTask to delete: {task.display_status()} {task.title}")
    confirm = get_string_input("Are you sure? (yes/no): ")

    if confirm and confirm.lower() in ('yes', 'y'):
        success = operations.delete_task(task_id)
        if success:
            print("✅ Task deleted successfully!")
        else:
            print(f"❌ Task ID {task_id} not found")
    else:
        print("❌ Delete cancelled")

def handle_toggle():
    """Handle toggle task status flow."""
    print("\n--- Toggle Task Status ---")

    task_id = get_int_input("Enter task ID to toggle: ")
    if task_id is None:
        print("❌ Toggle cancelled")
        return

    success = operations.toggle_task_status(task_id)
    if success:
        task = operations.get_task(task_id)
        print(f"✅ Task status updated to: {task.status}")
    else:
        print(f"❌ Task ID {task_id} not found")

def main():
    """Main application entry point."""
    print("🎯 Welcome to Todo App!")
    print("Type 'cancel' or 'back' at any prompt to return to menu")

    while True:
        display_menu()
        choice = input("\nEnter your choice (1-6): ").strip()

        if choice == "1":
            handle_create()
        elif choice == "2":
            handle_list()
        elif choice == "3":
            handle_update()
        elif choice == "4":
            handle_delete()
        elif choice == "5":
            handle_toggle()
        elif choice == "6":
            print("\n👋 Goodbye! All tasks will be lost (in-memory storage).")
            break
        else:
            print("❌ Invalid choice. Please select 1-6.")

        input("\nPress Enter to continue...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Application interrupted. Goodbye!")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        print("Please report this issue.")
```

**Design Notes**:
- Clear menu with numbered options (1-6)
- Helper functions `get_int_input()` and `get_string_input()` for validation
- Users can type "cancel" or "back" to abort any operation
- All handlers show clear success (✅) or error (❌) messages
- `display_tasks()` handles empty list with friendly message
- `handle_update()` shows current values before prompting
- `handle_delete()` requires confirmation before deletion
- Main loop catches `KeyboardInterrupt` (Ctrl+C) gracefully
- Global exception handler for unexpected errors
- "Press Enter to continue" pauses after each operation

## Feature Implementation Breakdown

### 1. Create Task

**User Flow**:
1. User selects menu option 1
2. System prompts for title (required)
3. System prompts for description (optional, can skip)
4. System validates title is not empty
5. System creates task with auto-assigned ID
6. System confirms creation with ID number

**Validation**:
- Title cannot be empty or whitespace-only
- Description defaults to empty string if skipped

**Error Handling**:
- Empty title → `ValueError` caught, display error, return to menu
- User types "cancel" → abort operation, return to menu

### 2. List Tasks

**User Flow**:
1. User selects menu option 2
2. System retrieves all tasks
3. If empty → display "No tasks yet. Create one to get started!"
4. If tasks exist → display formatted table with columns:
   - ID (left-aligned, 5 chars)
   - Status ([ ] or [x], 8 chars)
   - Title (left-aligned, 30 chars)
   - Description (truncated if >40 chars)

**Display Format**:
```
📋 You have 3 task(s):

ID    Status   Title                          Description
--------------------------------------------------------------------------------
1     [ ]      Buy groceries                  Milk, eggs, bread
2     [x]      Call dentist                   Schedule annual checkup
3     [ ]      Read Design Patterns book      Chapter 5 by Friday
```

### 3. Update Task

**User Flow**:
1. User selects menu option 3
2. System prompts for task ID
3. System validates task exists
4. System displays current task values
5. System prompts for new title (or blank to keep)
6. System prompts for new description (or blank to keep)
7. System prompts for status change (keep/complete/incomplete)
8. System validates new values
9. System updates only changed fields
10. System confirms update

**Validation**:
- Task ID must exist
- New title cannot be empty (if provided)
- Status must be "complete" or "incomplete" (if changed)

**Error Handling**:
- Invalid task ID → display error, return to menu
- Empty title → `ValueError`, display error, return to menu
- User cancels → abort operation, return to menu

### 4. Delete Task

**User Flow**:
1. User selects menu option 4
2. System prompts for task ID
3. System validates task exists
4. System displays task to be deleted
5. System asks for confirmation (yes/no)
6. If confirmed → delete task, confirm deletion
7. If not confirmed → abort, return to menu

**Validation**:
- Task ID must exist
- Confirmation required before deletion

**Error Handling**:
- Invalid task ID → display error, return to menu
- User declines confirmation → abort, return to menu

### 5. Toggle Task Status

**User Flow**:
1. User selects menu option 5
2. System prompts for task ID
3. System validates task exists
4. System flips status (incomplete → complete or complete → incomplete)
5. System confirms new status

**Logic**:
- If current status is "incomplete" → set to "complete"
- If current status is "complete" → set to "incomplete"

**Error Handling**:
- Invalid task ID → display error, return to menu

### 6. Exit Application

**User Flow**:
1. User selects menu option 6
2. System displays goodbye message
3. System reminds user data is lost (in-memory)
4. System exits cleanly

**Special Cases**:
- Ctrl+C (KeyboardInterrupt) → caught, display goodbye, exit
- Unexpected exception → caught, display error, suggest reporting

## Input Validation Strategy

### Menu Choice Validation
- Accept only "1", "2", "3", "4", "5", "6"
- Invalid → display "Invalid choice. Please select 1-6."
- Re-display menu and prompt again

### Task ID Validation
- Must be numeric integer
- Non-numeric → display "Please enter a valid number"
- Re-prompt (loop until valid or cancel)
- Allow "cancel" or "back" to abort

### Title Validation
- Required field - cannot be empty
- Strip whitespace before checking
- Empty after strip → reject with "Title is required"
- Re-prompt until valid or cancel

### Description Validation
- Optional field - can be empty
- Strip whitespace
- Allow blank input (converts to empty string)

### Status Validation
- Must be exactly "complete" or "incomplete"
- Validated in `operations.update_task()`
- Invalid → `ValueError` with clear message

### Cancel Mechanism
- Any input prompt accepts "cancel" or "back"
- Returns `None` to signal cancellation
- Handler functions check for `None` and abort gracefully

## Error Handling Approach

### Three-Tier Error Handling

**Tier 1: Input Validation (main.py)**
- Catch invalid input types (non-numeric for IDs)
- Validate input format before passing to operations
- Display clear error messages to user
- Re-prompt or return to menu

**Tier 2: Business Logic Validation (operations.py)**
- Validate business rules (empty title, invalid status)
- Raise `ValueError` with descriptive message
- No direct user interaction in this layer

**Tier 3: Storage Operations (storage.py)**
- Return `None` or `False` for not-found operations
- No exceptions thrown (return codes only)
- No direct user interaction in this layer

### Error Message Format

All error messages use consistent format:
- ❌ prefix for errors
- ✅ prefix for success
- 📝 prefix for information
- 📋 prefix for lists
- 👋 prefix for goodbye

**Examples**:
```
❌ Task ID 99 not found
❌ Please enter a valid number
❌ Task title cannot be empty
✅ Task created successfully! (ID: 1)
✅ Task updated successfully!
📝 No tasks yet. Create one to get started!
```

### Graceful Degradation

- Never crash on user input
- Always return to main menu after error
- Preserve application state (don't corrupt task list)
- Ctrl+C handled gracefully with goodbye message
- Unexpected exceptions caught at top level with error reporting

## Helper Functions and Utilities

### Input Helper Functions

**`get_int_input(prompt: str) -> Optional[int]`**
- Purpose: Prompt for integer with validation and cancel support
- Returns: integer or None if cancelled
- Handles: Non-numeric input, cancel/back commands

**`get_string_input(prompt: str, required: bool = False) -> Optional[str]`**
- Purpose: Prompt for string with optional requirement
- Returns: string or None if cancelled
- Handles: Empty input validation, cancel/back commands

### Display Helper Functions

**`display_menu()`**
- Purpose: Show main menu with options 1-6
- Output: Formatted menu with borders and clear options

**`display_tasks(tasks: List[Task])`**
- Purpose: Format and display task list as table
- Handles: Empty list (friendly message), long descriptions (truncation)
- Output: Table with ID, Status, Title, Description columns

### Handler Functions

**`handle_create()` `handle_list()` `handle_update()` `handle_delete()` `handle_toggle()`**
- Purpose: Implement user flow for each menu option
- Responsibilities: Input collection, validation, operations calls, feedback
- Error handling: Catch `ValueError`, check for None returns

## Execution Entry Point

### Running the Application

**Command**: `uv run src/main.py`

**Alternative** (if UV not used): `python src/main.py`

### Startup Sequence

1. Python interpreter loads `src/main.py`
2. Imports trigger module initialization:
   - `models.py` → Task dataclass defined
   - `storage.py` → TaskStorage class defined
   - `operations.py` → `_storage` singleton created (empty list, `_next_id=1`)
   - `main.py` → UI functions defined
3. `if __name__ == "__main__":` block executes
4. `main()` function called inside try-except
5. Welcome message displayed
6. Main loop begins (display menu → handle choice → repeat)
7. Loop continues until user selects option 6 (Exit)
8. Goodbye message displayed
9. Application terminates
10. All task data lost (in-memory only)

### Exit Paths

**Normal Exit**: User selects option 6
- Display goodbye message
- Remind about data loss
- Return from `main()`
- Python cleanup, process exits

**Keyboard Interrupt (Ctrl+C)**: User presses Ctrl+C
- `KeyboardInterrupt` caught at top level
- Display "Application interrupted. Goodbye!"
- Return from `main()`
- Python cleanup, process exits

**Unexpected Error**: Unhandled exception
- Generic exception caught at top level
- Display error message
- Suggest reporting issue
- Return from `main()`
- Python cleanup, process exits

## Testing Strategy (Manual for Phase 1)

### Test Scenarios (to be documented in tasks.md)

**Create Task Tests**:
1. Create task with title only
2. Create task with title and description
3. Attempt create with empty title → error
4. Cancel during title input → return to menu

**List Tasks Tests**:
1. List when no tasks exist → friendly message
2. List with 1 task
3. List with multiple tasks (mixed statuses)
4. List with long descriptions → truncation

**Update Task Tests**:
1. Update title only
2. Update description only
3. Update status only
4. Update multiple fields
5. Update non-existent task ID → error
6. Update with empty title → error
7. Cancel during update → return to menu

**Delete Task Tests**:
1. Delete existing task with confirmation
2. Decline delete confirmation → task remains
3. Delete non-existent task ID → error
4. Cancel during delete → return to menu

**Toggle Status Tests**:
1. Toggle incomplete → complete
2. Toggle complete → incomplete
3. Toggle non-existent task ID → error

**Edge Case Tests**:
1. Create 20+ tasks → performance OK
2. Invalid menu choice → error message
3. Non-numeric task ID → error message
4. Whitespace-only title → rejected
5. Empty list operations (update/delete) → error
6. Ctrl+C during operation → graceful exit

### Acceptance Criteria Verification

Each test scenario maps to acceptance scenarios in spec.md. Manual testing checklist to be created in tasks.md phase.

## Future Extensibility Considerations

### Phase 2 Enhancements (Persistence)

**Storage Layer Swap**:
- Replace `TaskStorage` in-memory list with file-based storage
- Interface remains same: `add()`, `get()`, `get_all()`, `update()`, `remove()`
- No changes needed in `operations.py` or `main.py`

**Possible Implementation**:
- JSON file: `tasks.json` with list of task dicts
- Load on `TaskStorage.__init__()`
- Save after each mutating operation (`add`, `update`, `remove`)

### Phase 3 Enhancements (Advanced Features)

**Additional Task Fields**:
- Add fields to `Task` dataclass: `priority`, `due_date`, `tags`
- Update `create_task()` and `update_task()` signatures
- Update UI prompts in handler functions

**Search/Filter**:
- Add `search_tasks(query: str)` to operations.py
- Add menu option 7: "Search Tasks"
- Add `handle_search()` to main.py

**API Layer**:
- Extract operations.py functions → REST API endpoints
- Keep console UI as separate client
- Shared models.py and storage.py

### Testability Design

**Unit Test Readiness**:
- Pure functions in operations.py (no side effects except storage)
- Storage layer isolated (can be mocked)
- Clear interfaces between layers
- No global state except module-level `_storage`

**Test Structure** (Phase 2):
```
tests/
├── test_models.py       # Task dataclass tests
├── test_storage.py      # TaskStorage tests
├── test_operations.py   # Business logic tests
└── test_integration.py  # End-to-end flow tests
```

## Implementation Risks and Mitigations

### Risk 1: ID Collision After Delete

**Scenario**: User deletes task ID 5, creates new task → gets ID 6 (not reusing 5)

**Mitigation**: By design - IDs always increment, never reuse
- Simplifies Phase 1 logic
- Avoids confusion with deleted tasks
- Phase 2 could implement ID reuse if needed

### Risk 2: Large Task Lists Performance

**Scenario**: 1000+ tasks → list display slow, linear search slow

**Mitigation**:
- Phase 1 scope: "at least 20 tasks" (SC-005)
- Linear search acceptable for <100 tasks
- Phase 2: implement dict-based lookup by ID

### Risk 3: User Confusion with Status Update

**Scenario**: Users expect separate "mark complete" option, not generic "update"

**Mitigation**:
- Menu option 5: "Toggle Task Status" - dedicated for completion
- Update option (3) also supports status change for completeness
- Clear prompts in `handle_update()` show current status

### Risk 4: Data Loss Surprise

**Scenario**: User forgets data is in-memory, surprised by loss on exit

**Mitigation**:
- Exit message: "All tasks will be lost (in-memory storage)"
- README prominently documents no persistence
- Welcome message can mention "session-only storage"

## Summary of Key Decisions

| Decision | Choice | Rationale |
|----------|--------|-----------|
| Data Structure | `@dataclass` Task | Type safety, extensibility, clean syntax |
| Storage Pattern | Dedicated `TaskStorage` class | Separation of concerns, easy to swap for persistence |
| ID Strategy | Auto-increment, no reuse | Simple, predictable, sufficient for Phase 1 |
| Operations Layer | Module-level functions | Clean API, stateless logic, easy to test |
| Error Handling | Three-tier (input/business/storage) | Clear responsibility, graceful degradation |
| Input Validation | Helper functions with cancel support | Consistent UX, reusable, user-friendly |
| Menu Structure | Numbered options (1-6) | Simple, intuitive, easy to extend |
| Status Display | [ ] and [x] indicators | Visual clarity, common todo convention |
| Confirmation | Required for delete only | Balance safety and usability |
| Exit Handling | Graceful with reminders | User-friendly, clear about data loss |

## Next Steps

1. **Create tasks.md** (via `/sp.tasks` command):
   - Break down implementation into testable tasks
   - Define manual test cases for each feature
   - Sequence tasks by dependency (models → storage → operations → main)

2. **Implement in order**:
   - Task 1: Create `models.py` with Task dataclass
   - Task 2: Create `storage.py` with TaskStorage class
   - Task 3: Create `operations.py` with CRUD functions
   - Task 4: Create `main.py` with CLI loop
   - Task 5: Manual testing of all flows

3. **Documentation**:
   - Update README.md with setup, installation, usage
   - Add code comments for complex logic
   - Record implementation PHRs

4. **Verification**:
   - Manual test against all acceptance scenarios in spec.md
   - Verify all success criteria met
   - Document any issues or deviations

This plan provides a complete blueprint for implementing Phase 1 without writing code yet. All architectural decisions are documented and justified, ready for the tasks breakdown phase.
