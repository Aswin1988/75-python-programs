# 52. Word Frequency

## Goal
Word Frequency.

## How it works
dict.get supplies a default for a missing key.

## Code
```python
counts = {}
for word in "red blue red".split():
    counts[word] = counts.get(word, 0) + 1
print(counts)
```

## Run it
```bash
python programs/07_dictionaries/52_word_frequency.py
```

## Example output
The output below excludes input prompts.

```text
{'red': 2, 'blue': 1}
```

## Try it yourself
Count words in a longer sentence.
