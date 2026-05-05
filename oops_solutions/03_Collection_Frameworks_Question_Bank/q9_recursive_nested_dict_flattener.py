# Problem 9: Recursive Nested Dictionary Flattener
# Flatten nested dicts into single level with dot-separated keys.

def flatten(d, prefix=""):
    result = {}
    for k, v in d.items():
        full_key = f"{prefix}.{k}" if prefix else k
        if isinstance(v, dict):
            result.update(flatten(v, full_key))
        else:
            result[full_key] = v
    return result

print(flatten({"a": {"b": {"c": 1}}}))  # Expected: {'a.b.c': 1}
