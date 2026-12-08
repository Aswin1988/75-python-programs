"""Second Largest."""

numbers = [10, 8, 10, 3]
unique = sorted(set(numbers))
if len(unique) >= 2:
    print(unique[-2])
else:
    print("No second largest value")
