# Problem 16: Merging Multiple Dictionaries (Deep Merge)
# Recursively merge nested dictionaries.

def deep_merge(d1, d2):
    result = dict(d1)
    for k, v in d2.items():
        if k in result and isinstance(result[k], dict) and isinstance(v, dict):
            result[k] = deep_merge(result[k], v)
        else:
            result[k] = v
    return result

print(deep_merge({"a": {"b": 1}}, {"a": {"c": 2}}))
# Expected: {'a': {'b': 1, 'c': 2}}
