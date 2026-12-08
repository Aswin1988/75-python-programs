# 27. Sum of Digits

## Goal
Sum of Digits.

## How it works
Convert a nonnegative integer to text, then add the integer value of each digit.

## Code
```python
number = 1234
total = 0
for digit in str(number):
    total += int(digit)
print(total)
```

## Run it
```bash
python programs/03_loops/27_sum_of_digits.py
```

## Example output
The output below excludes input prompts.

```text
10
```

## Try it yourself
Try 9876.
