# Problem 17: Recursive Data Flattener
# Flatten any level of nested list recursively.

def flatten(nested):
    result = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result

print(flatten([1, [2, [3, 4]], 5]))  # Expected: [1, 2, 3, 4, 5]
