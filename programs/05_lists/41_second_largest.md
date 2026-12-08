# 41. Second Largest

## Goal
Second Largest.

## How it works
A set removes duplicates before sorting distinct values.

## Code
```python
numbers = [10, 8, 10, 3]
unique = sorted(set(numbers))
if len(unique) >= 2:
    print(unique[-2])
else:
    print("No second largest value")
```

## Run it
```bash
python programs/05_lists/41_second_largest.py
```

## Example output
The output below excludes input prompts.

```text
8
```

## Try it yourself
Replace the list with `[5, 5]` and predict which branch runs.
