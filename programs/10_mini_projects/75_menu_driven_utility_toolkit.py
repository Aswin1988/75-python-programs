"""Menu-Driven Utility Toolkit."""

def square(number):
    return number * number

def double(number):
    return number * 2

while True:
    choice = input("1 Square / 2 Double / q Quit: ")
    if choice == "q":
        break
    if choice not in {"1", "2"}:
        print("Unknown choice")
        continue
    try:
        number = int(input("Whole number: "))
    except ValueError:
        print("Invalid number")
        continue
    if choice == "1":
        print("Square:", square(number))
    else:
        print("Double:", double(number))
