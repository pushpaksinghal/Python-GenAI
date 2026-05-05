# Problem 18: Word Frequency Equalizer
# Normalize word counts to the minimum frequency.

from collections import Counter

text = "apple apple banana banana banana"
counts = Counter(text.split())
min_freq = min(counts.values())
normalized = {word: min_freq for word in counts}
print(normalized)  # Expected: {'apple': 2, 'banana': 2}
