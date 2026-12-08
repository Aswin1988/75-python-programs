# 64. Rock Paper Scissors

## Goal
Rock Paper Scissors.

## How it works
A set stores the winning pairs. Each pair is a tuple containing the player move followed by the computer move.

## Code
```python
player = input("Rock, paper or scissors: ").strip().lower()
computer = "scissors"  # Fixed for a predictable first example.
wins = {("rock", "scissors"), ("paper", "rock"), ("scissors", "paper")}
if player not in {"rock", "paper", "scissors"}:
    print("Invalid choice")
elif player == computer:
    print("Tie")
elif (player, computer) in wins:
    print("You win")
else:
    print("Computer wins")
```

## Run it
```bash
python programs/09_utilities/64_rock_paper_scissors.py
```

Enter these values in order: `rock`.

## Example output
The output below excludes input prompts.

```text
You win
```

## Try it yourself
Choose the computer move randomly.
