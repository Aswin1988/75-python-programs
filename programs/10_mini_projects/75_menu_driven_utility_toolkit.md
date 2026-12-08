# 75. Menu-Driven Utility Toolkit

## Goal
Menu-Driven Utility Toolkit.

## How it works
A menu combines functions, loops and error handling.

## Code
```python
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
```

## Run it
```bash
python programs/10_mini_projects/75_menu_driven_utility_toolkit.py
```

Enter these values in order: `1`, `5`, `2`, `3`, `q`.

## Example output
The output below excludes input prompts.

```text
Square: 25
Double: 6
```

## Try it yourself
Add a third utility.
