# 30. Palindrome Checker

## Goal
Palindrome Checker.

## How it works
Convert the text to lowercase and remove whitespace, then compare the result with its reversal. Punctuation still affects the comparison.

## Code
```python
text = "Race car"
cleaned = "".join(text.lower().split())
print("Palindrome" if cleaned == cleaned[::-1] else "Not palindrome")
```

## Run it
```bash
python programs/04_strings/30_palindrome_checker.py
```

## Example output
The output below excludes input prompts.

```text
Palindrome
```

## Try it yourself
Try Never odd or even.
