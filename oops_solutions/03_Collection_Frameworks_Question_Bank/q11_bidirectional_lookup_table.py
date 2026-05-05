# Problem 11: Bidirectional Lookup Table
# Build forward and reverse dictionaries for two-way lookup.

def bidirectional(mapping):
    forward = mapping
    reverse = {v: k for k, v in mapping.items()}
    return forward, reverse

fwd, rev = bidirectional({"Alex": 101, "Neha": 102})
print(fwd)  # {'Alex': 101, 'Neha': 102}
print(rev)  # {101: 'Alex', 102: 'Neha'}
