"""Fibonacci Sequence."""

a, b = 0, 1
sequence = []
for _ in range(8):
    sequence.append(a)
    a, b = b, a + b
print(sequence)
