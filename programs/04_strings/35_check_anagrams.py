"""Check Anagrams."""

first, second = "Listen", "Silent"
a = sorted(first.lower().replace(" ", ""))
b = sorted(second.lower().replace(" ", ""))
print("Anagrams" if a == b else "Not anagrams")
