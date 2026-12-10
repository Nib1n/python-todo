"""A simple command-line to-do list.

Usage:
    python todo.py add "Buy milk"
    python todo.py list
    python todo.py done 1
    python todo.py remove 1
"""
#feature-search
#updated todo app.......................
import json
import sys
from pathlib import Path

DATA_FILE = Path(__file__).parent / "tasks.json"

print("hii")
def load_tasks():
    if DATA_FILE.exists():
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    return []


def save_tasks(tasks):
    DATA_FILE.write_text(json.dumps(tasks, indent=2), encoding="utf-8")


def add_task(text):
    tasks = load_tasks()
    tasks.append({"text": text, "done": False})
    save_tasks(tasks)
    print(f'Added: "{text}"')


def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks yet. Add one with: python todo.py add \"Your task\"")
        return
    for number, task in enumerate(tasks, start=1):
        mark = "x" if task["done"] else " "
        print(f"{number}. [{mark}] {task['text']}")


def get_index(tasks, number_text):
    if not number_text.isdigit() or not 1 <= int(number_text) <= len(tasks):
        print(f"There is no task number {number_text}.")
        return None
    return int(number_text) - 1


def mark_done(number_text):
    tasks = load_tasks()
    index = get_index(tasks, number_text)
    if index is not None:
        tasks[index]["done"] = True
        save_tasks(tasks)
        print(f'Done: "{tasks[index]["text"]}"')


def remove_task(number_text):
    tasks = load_tasks()
    index = get_index(tasks, number_text)
    if index is not None:
        removed = tasks.pop(index)
        save_tasks(tasks)
        print(f'Removed: "{removed["text"]}"')


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return

    command = sys.argv[1]
    argument = " ".join(sys.argv[2:])

    if command == "add" and argument:
        add_task(argument)
    elif command == "list":
        list_tasks()
    elif command == "done" and argument:
        mark_done(argument)
    elif command == "remove" and argument:
        remove_task(argument)
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
