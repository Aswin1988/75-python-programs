"""Contact Book."""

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
