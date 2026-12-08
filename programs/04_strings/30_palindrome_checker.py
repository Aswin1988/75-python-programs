"""Palindrome Checker."""

text = "Race car"
cleaned = "".join(text.lower().split())
print("Palindrome" if cleaned == cleaned[::-1] else "Not palindrome")
