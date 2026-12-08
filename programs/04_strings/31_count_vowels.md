# 31. Count Vowels

## Goal
Count Vowels.

## How it works
Convert the text to lowercase, then count characters in the set of English vowel letters a, e, i, o and u.

## Code
```python
text = "Education"
count = 0
for char in text.lower():
    if char in "aeiou":
        count += 1
print(count)
```

## Run it
```bash
python programs/04_strings/31_count_vowels.py
```

## Example output
The output below excludes input prompts.

```text
5
```

## Try it yourself
Count consonants too.
