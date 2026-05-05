# Problem 4: Top 3 Most Used Commands
# Find top N commands using Counter.most_common().

from collections import Counter

commands = ["init", "push", "push", "commit", "push", "init"]
top3 = Counter(commands).most_common(3)
print(top3)  # Expected: [('push', 3), ('init', 2), ('commit', 1)]
