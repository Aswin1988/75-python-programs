# 24. Prime Number Checker

## Goal
Prime Number Checker.

## How it works
A loop checks possible factors up to the square root.

## Code
```python
number = int(input("Number: "))
is_prime = number >= 2
factor = 2
while is_prime and factor * factor <= number:
    if number % factor == 0:
        is_prime = False
    factor += 1
print("Prime" if is_prime else "Not prime")
```

## Run it
```bash
python programs/03_loops/24_prime_number_checker.py
```

Enter these values in order: `29`.

## Example output
The output below excludes input prompts.

```text
Prime
```

## Try it yourself
Try 1 and 49.
