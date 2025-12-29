"""
Main entry point for the Todo App console interface.

This module provides the interactive CLI for managing tasks.
"""

from typing import Optional
import src.operations as operations


def display_menu():
    """Display main menu options."""
    print("\n" + "=" * 50)
    print("         TODO APP - MAIN MENU")
    print("=" * 50)
    print("1. Create Task")
    print("2. List Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Toggle Task Status")
    print("6. Exit")
    print("=" * 50)


def display_tasks(tasks):
    """
    Display all tasks in formatted table.

    Args:
        tasks: List of Task objects to display
    """
    if not tasks:
        print("\n📝 No tasks yet. Create one to get started!")
        return

    print(f"\n📋 You have {len(tasks)} task(s):\n")
    print(f"{'ID':<5} {'Status':<8} {'Title':<30} {'Description'}")
    print("-" * 80)

    for task in tasks:
        # Truncate long descriptions
        desc = (
            task.description[:40] + "..."
            if len(task.description) > 40
            else task.description
        )
        print(f"{task.id:<5} {task.display_status():<8} {task.title:<30} {desc}")


def get_int_input(prompt: str) -> Optional[int]:
    """
    Prompt for integer input with validation.

    Args:
        prompt: The prompt message to display

    Returns:
        Integer value or None if user cancels
    """
    while True:
        user_input = input(prompt).strip()
        if user_input.lower() in ("cancel", "back", ""):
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
        if user_input.lower() in ("cancel", "back"):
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

    if confirm and confirm.lower() in ("yes", "y"):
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
