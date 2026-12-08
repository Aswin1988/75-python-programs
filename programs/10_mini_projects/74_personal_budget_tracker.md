# 74. Personal Budget Tracker

## Goal
Personal Budget Tracker.

## How it works
Subtracting example expenses from a fictional budget shows the remainder.

## Code
```python
budget = 1000
expenses = {"books": 200, "transport": 150, "food": 300}
print("Remaining:", budget - sum(expenses.values()))
```

## Run it
```bash
python programs/10_mini_projects/74_personal_budget_tracker.py
```

## Example output
The output below excludes input prompts.

```text
Remaining: 350
```

## Try it yourself
Add a category breakdown.
