"""Basic Banking Simulator."""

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
