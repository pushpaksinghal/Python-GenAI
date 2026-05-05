# Problem 8: Top-N Frequent Words
# Return top N most frequent words using Counter.

from collections import Counter

def top_n_words(text, n):
    return Counter(text.split()).most_common(n)

print(top_n_words("great service great product", 2))
# Expected: [('great', 2), ('service', 1)]
