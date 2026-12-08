"""Prime Number Checker."""

number = int(input("Number: "))
is_prime = number >= 2
factor = 2
while is_prime and factor * factor <= number:
    if number % factor == 0:
        is_prime = False
    factor += 1
print("Prime" if is_prime else "Not prime")
