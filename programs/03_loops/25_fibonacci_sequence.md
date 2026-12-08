# 25. Fibonacci Sequence

## Goal
Fibonacci Sequence.

## How it works
Each new term is the sum of the previous two.

## Code
```python
a, b = 0, 1
sequence = []
for _ in range(8):
    sequence.append(a)
    a, b = b, a + b
print(sequence)
```

## Run it
```bash
python programs/03_loops/25_fibonacci_sequence.py
```

## Example output
The output below excludes input prompts.

```text
[0, 1, 1, 2, 3, 5, 8, 13]
```

## Try it yourself
Generate 12 terms.
