# 53. Simple Phonebook

## Goal
Simple Phonebook.

## How it works
Dictionary lookup retrieves a value by name.

## Code
```python
contacts = {"Sam": "555-0101", "Mira": "555-0102"}
print(contacts.get("Mira", "Not found"))
```

## Run it
```bash
python programs/07_dictionaries/53_simple_phonebook.py
```

## Example output
The output below excludes input prompts.

```text
555-0102
```

## Try it yourself
Look up a name that is missing and observe the default message.
