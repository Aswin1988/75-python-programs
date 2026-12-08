# 65. Number Guessing Game

## Goal
Number Guessing Game.

## How it works
A loop accepts whole numbers from 1 through 10 and gives feedback until the player guesses the target or enters `q`.

## Code
```python
target = 7  # Fixed for learning and repeatable testing.
while True:
    guess = input("Guess 1-10 (q to quit): ").strip()
    if guess.lower() == "q":
        break
    try:
        number = int(guess)
    except ValueError:
        print("Enter a whole number")
        continue
    if not 1 <= number <= 10:
        print("Enter a number from 1 to 10")
        continue
    if number == target:
        print("Correct!")
        break
    print("Too low" if number < target else "Too high")
```

## Run it
```bash
python programs/09_utilities/65_number_guessing_game.py
```

Enter these values in order: `3`, `7`.

## Example output
The output below excludes input prompts.

```text
Too low
Correct!
```

## Try it yourself
Replace the fixed target with randint.
