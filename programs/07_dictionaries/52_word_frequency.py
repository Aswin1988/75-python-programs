"""Word Frequency."""

counts = {}
for word in "red blue red".split():
    counts[word] = counts.get(word, 0) + 1
print(counts)
