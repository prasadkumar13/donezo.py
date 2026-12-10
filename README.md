# donezo.py — To-Do List CLI

A lightweight, beginner-friendly command-line to-do list manager in Python that persists your tasks in a local JSON file.

## What It Does

`donezo.py` lets you manage your daily tasks directly from the terminal through an interactive menu. You can add tasks, view all pending and completed items, mark tasks as done, and delete tasks you no longer need.

## How to Run

Make sure you have Python 3 installed, then run from inside the project folder:

```bash
python todo.py
```

## Menu Options

When you start `donezo.py`, it displays the welcome banner and loops through this menu until you exit:

1. **Add task** — Prompts for a task description and saves it as pending (`[ ]`).
2. **List tasks** — Displays all tasks numbered with `[ ]` for pending or `[✓]` for done (or `No tasks yet.` if empty).
3. **Mark task done** — Displays the list, asks for the task number, marks it `[✓]`, and saves.
4. **Delete task** — Displays the list, asks for the task number, removes it, and saves.
5. **Exit** — Closes the program.

## How JSON Saving Works

- Tasks are stored in `tasks.json` in the same folder as `todo.py`.
- Each task is saved as a JSON object with `"text"` (string) and `"done"` (boolean, starting as `false`).
- If `tasks.json` does not exist on startup, `donezo.py` starts cleanly with an empty list (`[]`).
- Every change (adding, marking done, or deleting) writes the updated list to `tasks.json` immediately so your tasks persist across runs.
