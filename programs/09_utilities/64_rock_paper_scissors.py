"""Rock Paper Scissors."""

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
