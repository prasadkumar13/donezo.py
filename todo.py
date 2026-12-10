"""donezo.py — A simple, persistent command-line to-do list."""

import json
import sys
from pathlib import Path

# Store tasks.json in the same folder as this script.
TASKS_FILE = Path(__file__).resolve().parent / "tasks.json"


def load_tasks() -> list[dict]:
    """Load tasks from tasks.json, or return an empty list if missing."""
    if not TASKS_FILE.exists():
        return []
    try:
        data = json.loads(TASKS_FILE.read_text(encoding="utf-8"))
        if isinstance(data, list):
            return data
    except (json.JSONDecodeError, OSError):
        print("Warning: Could not read tasks.json cleanly. Starting with an empty list.")
    return []


def save_tasks(tasks: list[dict]) -> None:
    """Write the current task list to tasks.json immediately."""
    TASKS_FILE.write_text(json.dumps(tasks, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def list_tasks(tasks: list[dict]) -> None:
    """Display all tasks numbered with [ ] for pending and [✓] for done."""
    if not tasks:
        print("No tasks yet.")
        return
    for index, task in enumerate(tasks, start=1):
        mark = "✓" if task.get("done") else " "
        print(f"{index}. [{mark}] {task.get('text', '')}")


def add_task(tasks: list[dict]) -> None:
    """Prompt for a task description, append it with done=False, and save."""
    text = input("Enter task: ").strip()
    if not text:
        print("Task cannot be empty.")
        return
    tasks.append({"text": text, "done": False})
    save_tasks(tasks)
    print(f"Added: {text}")


def _prompt_task_number(tasks: list[dict], action: str) -> int | None:
    """Show the list and ask for a valid 1-based task index."""
    if not tasks:
        print("No tasks yet.")
        return None
    list_tasks(tasks)
    raw = input(f"Enter task number to {action}: ").strip()
    try:
        number = int(raw)
    except ValueError:
        print("Invalid input. Please enter a number.")
        return None
    if number < 1 or number > len(tasks):
        print(f"Invalid task number. Choose between 1 and {len(tasks)}.")
        return None
    return number - 1


def mark_done(tasks: list[dict]) -> None:
    """Mark a selected task as done and save immediately."""
    idx = _prompt_task_number(tasks, "mark done")
    if idx is None:
        return
    tasks[idx]["done"] = True
    save_tasks(tasks)
    print(f"Marked done: {tasks[idx]['text']}")


def delete_task(tasks: list[dict]) -> None:
    """Delete a selected task and save immediately."""
    idx = _prompt_task_number(tasks, "delete")
    if idx is None:
        return
    removed = tasks.pop(idx)
    save_tasks(tasks)
    print(f"Deleted: {removed['text']}")


def print_banner() -> None:
    """Print the donezo.py welcome banner."""
    print("=" * 34)
    print("  Welcome to donezo.py")
    print("=" * 34)


def print_menu() -> None:
    """Print the main menu options."""
    print("\nMenu:")
    print("1. Add task")
    print("2. List tasks")
    print("3. Mark task done")
    print("4. Delete task")
    print("5. Exit")


def main() -> None:
    """Run the interactive to-do list menu loop."""
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    tasks = load_tasks()
    print_banner()

    while True:
        print_menu()
        try:
            choice = input("Choose an option (1-5): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            list_tasks(tasks)
        elif choice == "3":
            mark_done(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-5.")


if __name__ == "__main__":
    main()
