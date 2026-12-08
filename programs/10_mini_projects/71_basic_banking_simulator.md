# 71. Basic Banking Simulator

## Goal
Basic Banking Simulator.

## How it works
Integer amounts and condition checks model a fictional account, not real transactions.

## Code
```python
balance = 0
while True:
    parts = input("deposit N / withdraw N / balance / quit: ").split()
    if parts == ["quit"]:
        break
    if parts == ["balance"]:
        print("Balance:", balance)
        continue
    if len(parts) != 2 or parts[0] not in {"deposit", "withdraw"}:
        print("Unknown command")
        continue
    try:
        amount = int(parts[1])
        if amount <= 0:
            raise ValueError
    except ValueError:
        print("Use a positive whole amount")
        continue
    if parts[0] == "deposit":
        balance += amount
    elif amount <= balance:
        balance -= amount
    else:
        print("Insufficient balance")
```

## Run it
```bash
python programs/10_mini_projects/71_basic_banking_simulator.py
```

Enter these values in order: `deposit 100`, `withdraw 30`, `balance`, `quit`.

## Example output
The output below excludes input prompts.

```text
Balance: 70
```

## Try it yourself
Add a transaction history.
