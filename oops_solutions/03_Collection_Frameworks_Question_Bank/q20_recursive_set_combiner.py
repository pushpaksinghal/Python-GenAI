# Problem 20: Recursive Set Combiner
# Flatten and union all nested sets recursively.

def combine_sets(collection):
    result = set()
    for item in collection:
        if isinstance(item, (set, frozenset)):
            result |= combine_sets(item)
        else:
            result.add(item)
    return result

nested = {frozenset({"read"}), frozenset({"write", "execute"})}
print(combine_sets(nested))  # Expected: {'read', 'write', 'execute'}
