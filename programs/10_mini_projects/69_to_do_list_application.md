# 69. To-Do List Application

## Goal
To-Do List Application.

## How it works
A loop accepts commands and a list stores tasks in memory.

## Code
```python
tasks = []
while True:
    command = input("add TASK / list / quit: ").strip()
    if command == "quit":
        break
    if command.startswith("add ") and command[4:].strip():
        tasks.append(command[4:].strip())
    elif command == "list":
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")
    else:
        print("Unknown command")
```

## Run it
```bash
python programs/10_mini_projects/69_to_do_list_application.py
```

Enter these values in order: `add Read`, `list`, `quit`.

## Example output
The output below excludes input prompts.

```text
1. Read
```

## Try it yourself
Add a remove command.
