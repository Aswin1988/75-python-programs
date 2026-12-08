# 35. Check Anagrams

## Goal
Check Anagrams.

## How it works
Convert both strings to lowercase, remove ordinary spaces and sort the remaining characters. Equal sorted lists show that both strings contain the same characters with the same counts.

## Code
```python
first, second = "Listen", "Silent"
a = sorted(first.lower().replace(" ", ""))
b = sorted(second.lower().replace(" ", ""))
print("Anagrams" if a == b else "Not anagrams")
```

## Run it
```bash
python programs/04_strings/35_check_anagrams.py
```

## Example output
The output below excludes input prompts.

```text
Anagrams
```

## Try it yourself
Try listen and silent with uppercase letters.
