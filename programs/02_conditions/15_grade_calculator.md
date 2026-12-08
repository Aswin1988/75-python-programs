# 15. Grade Calculator

## Goal
Grade Calculator.

## How it works
Ordered comparisons classify scores using example thresholds.

## Code
```python
score = int(input("Score (0-100): "))
if not 0 <= score <= 100:
    print("Invalid score")
elif score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
else:
    print("Needs practice")
```

## Run it
```bash
python programs/02_conditions/15_grade_calculator.py
```

Enter these values in order: `82`.

## Example output
The output below excludes input prompts.

```text
B
```

## Try it yourself
Add a plus grade.
