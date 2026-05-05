# Problem 27: Recursive Key Merger Across Configurations
# Recursively merge dicts, summing numeric values on overlap.

def recursive_merge(d1, d2):
    result = dict(d1)
    for k, v in d2.items():
        if k in result:
            if isinstance(result[k], dict) and isinstance(v, dict):
                result[k] = recursive_merge(result[k], v)
            elif isinstance(result[k], (int, float)) and isinstance(v, (int, float)):
                result[k] = result[k] + v
            else:
                result[k] = v
        else:
            result[k] = v
    return result

print(recursive_merge({"CPU": {"Core": 4}}, {"CPU": {"Core": 2}}))
# Expected: {'CPU': {'Core': 6}}
