"""Number Guessing Game."""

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
