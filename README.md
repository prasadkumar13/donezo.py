# donezo.py — To-Do List CLI

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![JSON](https://img.shields.io/badge/Storage-JSON-lightgrey)

A lightweight **command-line to-do list** in Python that actually remembers: tasks are saved to a local `tasks.json` file, so your list survives closing the program. Add tasks, tick them done, delete them — all from a simple numbered menu.

Part of my daily mini-project streak (Day 8) and the **1000 Projects** ladder — named under my group-wise brand system: Python tools get `.py`.

## ✨ Features

- **Persistent tasks** — every change is written to `tasks.json` immediately; reopen tomorrow and your list is still there
- **Full menu loop** — add, list, mark done, delete, exit — no command-line flags to memorise
- **Status marks** — pending tasks show `[ ]`, finished ones show `[✓]`
- **Crash-proof input** — a wrong task number gets a friendly error and a trip back to the menu, never a traceback
- **Zero dependencies** — pure Python standard library (`json`), nothing to install

## 🚀 How to Run

```bash
git clone https://github.com/prasadkumar13/donezo.py.git
cd donezo.py
python todo.py
```

## 🖥️ Example Session

```
=== donezo.py ===
1. Add task
2. List tasks
3. Mark task done
4. Delete task
5. Exit

> 2
1. [✓] Buy groceries
2. [ ] Finish the mini-project streak
```

## ⚙️ How It Works

1. On start, `load_tasks()` reads `tasks.json` — or starts empty if the file doesn't exist yet
2. Each menu action edits the in-memory list of `{"text": ..., "done": ...}` dicts
3. `save_tasks()` writes the whole list back to `tasks.json` after every change

That save/load cycle is the same idea behind every real app's database, in its smallest form.

## 📁 Project Structure

```
├── todo.py       # Menu loop + add / list / done / delete logic
└── tasks.json    # Your saved tasks (created automatically)
```

## 👨‍💻 Author

**Prasad Kumar Pradhan** — CSE (AI & ML) undergraduate at GITA Autonomous College, Bhubaneswar.

- GitHub: [@prasadkumar13](https://github.com/prasadkumar13)
- LinkedIn: [prasad-kumar](https://www.linkedin.com/in/prasad-kumar-b47bb7378)
