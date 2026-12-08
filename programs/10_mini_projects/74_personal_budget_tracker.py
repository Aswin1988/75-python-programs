"""Personal Budget Tracker."""

budget = 1000
expenses = {"books": 200, "transport": 150, "food": 300}
print("Remaining:", budget - sum(expenses.values()))
