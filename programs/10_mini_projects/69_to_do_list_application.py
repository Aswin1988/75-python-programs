"""To-Do List Application."""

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
