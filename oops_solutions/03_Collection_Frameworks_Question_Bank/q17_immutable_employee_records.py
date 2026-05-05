# Problem 17: Immutable Employee Records
# Use tuple/frozenset to create immutable records.

record = ("id_001", "Alex", "Engineering")
print(record)

# frozenset cannot be modified
fs = frozenset({"id": 1, "name": "Alex"})
try:
    fs.add("new_field")
except AttributeError as e:
    print(f"TypeError on modification: {e}")
