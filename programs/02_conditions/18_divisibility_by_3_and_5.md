# 18. Divisibility by 3 and 5

## Goal
Divisibility by 3 and 5.

## How it works
and requires both conditions to be true.

## Code
```python
number = int(input("Number: "))
if number % 3 == 0 and number % 5 == 0:
    print("Divisible by both")
else:
    print("Not divisible by both")
```

## Run it
```bash
python programs/02_conditions/18_divisibility_by_3_and_5.py
```

Enter these values in order: `30`.

## Example output
The output below excludes input prompts.

```text
Divisible by both
```

## Try it yourself
Try a number divisible only by 3.
