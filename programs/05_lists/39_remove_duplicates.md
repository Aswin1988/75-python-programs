# 39. Remove Duplicates

## Goal
Remove Duplicates.

## How it works
Membership testing preserves first occurrence order.

## Code
```python
numbers = [3, 1, 3, 2, 1]
unique = []
for number in numbers:
    if number not in unique:
        unique.append(number)
print(unique)
```

## Run it
```bash
python programs/05_lists/39_remove_duplicates.py
```

## Example output
The output below excludes input prompts.

```text
[3, 1, 2]
```

## Try it yourself
Try a list of names.
