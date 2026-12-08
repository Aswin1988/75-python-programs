# 70. Contact Book

## Goal
Contact Book.

## How it works
A dictionary can store and retrieve fictional contact details interactively.

## Code
```python
contacts = {}
while True:
    command = input("add NAME NUMBER / find NAME / quit: ").split()
    if command == ["quit"]:
        break
    if len(command) == 3 and command[0] == "add":
        contacts[command[1]] = command[2]
    elif len(command) == 2 and command[0] == "find":
        print(contacts.get(command[1], "Not found"))
    else:
        print("Unknown command")
```

## Run it
```bash
python programs/10_mini_projects/70_contact_book.py
```

Enter these values in order: `add Sam 555-0101`, `find Sam`, `quit`.

## Example output
The output below excludes input prompts.

```text
555-0101
```

## Try it yourself
Add a delete command.
