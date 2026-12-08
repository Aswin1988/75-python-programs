"""Handle Invalid Number Input."""

try:
    number = int(input("Whole number: "))
    print(number * 2)
except ValueError:
    print("Please enter a whole number.")
