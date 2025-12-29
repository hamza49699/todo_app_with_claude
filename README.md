# Todo App - Phase 1: In-Memory Console

A basic command-line todo application that stores tasks in memory, built as a learning project using spec-driven development principles.

## Features

- **Create Tasks**: Add tasks with a title and optional description
- **List Tasks**: View all your tasks with status indicators ([ ] incomplete, [x] complete)
- **Update Tasks**: Modify task title, description, or status
- **Delete Tasks**: Remove tasks you no longer need
- **Toggle Status**: Quick toggle between complete/incomplete
- **Exit**: Close the application gracefully

## Requirements

- Python 3.13 or higher
- UV package manager (recommended) or standard Python

## Installation

### Using UV (Recommended)

```bash
# Clone or navigate to the project directory
cd todo_app

# Run directly with UV
uv run src/main.py
```

### Using Standard Python

```bash
# Navigate to the project directory
cd todo_app

# Run with Python
python src/main.py
```

## Usage

When you launch the application, you'll see an interactive menu:

```
==================================================
         TODO APP - MAIN MENU
==================================================
1. Create Task
2. List Tasks
3. Update Task
4. Delete Task
5. Toggle Task Status
6. Exit
==================================================
```

### Creating a Task

1. Select option `1` from the main menu
2. Enter a title (required)
3. Enter a description (optional, press Enter to skip)
4. The task will be assigned an auto-incrementing ID

### Listing Tasks

Select option `2` to see all your tasks in a formatted table:

```
📋 You have 3 task(s):

ID    Status   Title                          Description
--------------------------------------------------------------------------------
1     [ ]      Buy groceries                  Milk, eggs, bread
2     [x]      Call dentist                   Schedule annual checkup
3     [ ]      Read Design Patterns book      Chapter 5 by Friday
```

### Updating a Task

1. Select option `3` from the main menu
2. Enter the task ID
3. Provide new values (leave blank to keep current values)
4. Choose status: keep current, mark complete, or mark incomplete

### Deleting a Task

1. Select option `4` from the main menu
2. Enter the task ID
3. Confirm deletion (yes/no)

### Toggling Task Status

1. Select option `5` from the main menu
2. Enter the task ID
3. Status will flip between complete and incomplete

### Exiting

Select option `6` to exit the application.

**⚠️ Important**: All data is stored in memory only. When you exit the application, all tasks will be lost.

## Project Structure

```
todo_app/
├── src/
│   ├── __init__.py      # Package initialization
│   ├── main.py          # Entry point, CLI interface
│   ├── models.py        # Task data model
│   ├── storage.py       # In-memory storage manager
│   └── operations.py    # Business logic (CRUD operations)
├── pyproject.toml       # Project configuration
└── README.md            # This file
```

## Architecture

The application follows a layered architecture:

- **Data Model Layer** (`models.py`): Task dataclass definition
- **Storage Layer** (`storage.py`): In-memory task collection management
- **Business Logic Layer** (`operations.py`): CRUD operations with validation
- **UI Layer** (`main.py`): Interactive console interface

## Limitations (Phase 1)

- **No Persistence**: All data is lost when you exit the application
- **Single User**: Designed for one user at a time
- **Console Only**: No web interface or GUI
- **Basic Features**: No search, filters, priorities, or due dates

These limitations are intentional for Phase 1. Future phases may add persistence, additional features, and more sophisticated functionality.

## Development

This project was built using spec-driven development with:
- Feature specification defining requirements
- Implementation plan outlining architecture
- Task breakdown for structured development
- Manual testing for Phase 1 validation

## License

This is a learning project. Feel free to use and modify as needed.

## Contributing

This is Phase 1 of a learning project. Contributions and feedback are welcome!

## Support

For issues or questions, please refer to the specification and implementation plan in the `specs/` directory.
