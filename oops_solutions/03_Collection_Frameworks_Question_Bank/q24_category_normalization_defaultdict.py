# Problem 24: Category Normalization using defaultdict(set)
# Merge product IDs into shared categories.

from collections import defaultdict

records = [("electronics", "P1"), ("gadgets", "P1"), ("electronics", "P2")]
category_map = defaultdict(set)
for category, product in records:
    category_map[category].add(product)

print({k: v for k, v in category_map.items()})
# Expected: {'electronics': {'P1', 'P2'}, 'gadgets': {'P1'}}
