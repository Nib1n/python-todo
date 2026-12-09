# Simple To-Do List

A tiny command-line to-do list written in Python. No extra libraries needed.

## Requirements

- Python 3.8 or newer

## How to use

```bash
python todo.py add "Buy milk"     # add a task
python todo.py list               # show all tasks
python todo.py done 1             # mark task 1 as done
python todo.py remove 1           # delete task 1
```

Example output:

```
1. [x] Buy milk
2. [ ] Learn Git
```

Tasks are saved in a `tasks.json` file next to the script.
