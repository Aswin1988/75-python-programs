# 46. Recursive Factorial

## Goal
Recursive Factorial.

## How it works
Use a small nonnegative integer. The function returns 1 for 0 or 1. For larger inputs, it multiplies the input by the factorial of the previous integer.

## Code
```python
def factorial(n):
    if n < 0:
        raise ValueError("Use a nonnegative integer")
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))
```

## Run it
```bash
python programs/06_functions/46_recursive_factorial.py
```

## Example output
The output below excludes input prompts.

```text
120
```

## Try it yourself
Try zero.
