# Problem 14: Unique Word Extraction from File
# Collect and deduplicate words using a set, then sort.

text = "Python is great and Python is powerful"
unique_words = sorted(set(text.split()))
print(unique_words)
# Expected: ['Python', 'and', 'great', 'is', 'powerful']
