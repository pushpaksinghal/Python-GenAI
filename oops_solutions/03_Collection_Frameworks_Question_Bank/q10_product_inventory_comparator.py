# Problem 10: Product Inventory Comparator
# Find discrepancies between warehouse inventories using Counter subtraction.

from collections import Counter

W1 = Counter({"A": 10, "B": 5})
W2 = Counter({"A": 8, "B": 7})
diff = W1 - W2
print(diff)  # Counter({'A': 2}) — positive differences only

# For full diff including negatives:
for key in set(W1) | set(W2):
    delta = W1[key] - W2[key]
    print(f"{key}: {delta:+d}")
