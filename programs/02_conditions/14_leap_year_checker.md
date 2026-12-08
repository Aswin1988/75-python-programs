# 14. Leap Year Checker

## Goal
Leap Year Checker.

## How it works
A Gregorian leap year is divisible by 4 except centuries not divisible by 400.

## Code
```python
year = int(input("Year: "))
if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    print("Leap year")
else:
    print("Not a leap year")
```

## Run it
```bash
python programs/02_conditions/14_leap_year_checker.py
```

Enter these values in order: `2000`.

## Example output
The output below excludes input prompts.

```text
Leap year
```

## Try it yourself
Test 1900 and 2024.
