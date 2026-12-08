"""Sum of Digits."""

number = 1234
total = 0
for digit in str(number):
    total += int(digit)
print(total)
