# Problem 15: Recursive Key Counter
# Count all keys in nested JSON/dict objects recursively.

def count_keys(d):
    total = 0
    for key, value in d.items():
        total += 1
        if isinstance(value, dict):
            total += count_keys(value)
    return total

data = {"a": {"b": {"c": 1}}, "d": 2}
print(count_keys(data))  # Expected: 4
