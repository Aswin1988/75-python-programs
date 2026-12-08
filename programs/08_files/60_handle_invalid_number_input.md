# 60. Handle Invalid Number Input

## Goal
Handle Invalid Number Input.

## How it works
try and except handle a conversion error gracefully.

## Code
```python
try:
    number = int(input("Whole number: "))
    print(number * 2)
except ValueError:
    print("Please enter a whole number.")
```

## Run it
```bash
python programs/08_files/60_handle_invalid_number_input.py
```

Enter these values in order: `abc`.

## Example output
The output below excludes input prompts.

```text
Please enter a whole number.
```

## Try it yourself
Try entering 42.
