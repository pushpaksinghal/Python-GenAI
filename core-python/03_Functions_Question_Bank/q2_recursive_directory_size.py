# Problem 2: Recursive Directory Size Calculator
# Recursively sum file sizes in a nested directory tree.

def directory_size(tree):
    total = 0
    for value in tree.values():
        if isinstance(value, dict):
            total += directory_size(value)
        else:
            total += value
    return total

tree = {"dir1": {"file1": 2, "file2": 3}, "dir2": {"file3": 5}}
print(f"{directory_size(tree)} MB")  # Expected: 10 MB
