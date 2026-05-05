# Problem 26: Multi-Level Counter Analytics
# Track region-product click counts with nested defaultdict(Counter).

from collections import defaultdict, Counter

clicks = defaultdict(Counter)
data = [("IN", "Mobile"), ("IN", "Laptop"), ("US", "Mobile")]
for region, product in data:
    clicks[region][product] += 1

print(dict(clicks))
# Expected: {'IN': Counter({'Mobile': 1, 'Laptop': 1}), 'US': Counter({'Mobile': 1})}
