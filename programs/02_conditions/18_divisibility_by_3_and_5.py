"""Divisibility by 3 and 5."""

number = int(input("Number: "))
if number % 3 == 0 and number % 5 == 0:
    print("Divisible by both")
else:
    print("Not divisible by both")
