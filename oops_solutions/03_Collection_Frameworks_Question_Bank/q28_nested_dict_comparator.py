# Problem 28: Nested Dictionary Comparator
# Recursively list mismatched keys/values between two nested dicts.

def compare_dicts(d1, d2, path=""):
    for k in set(d1) | set(d2):
        full_path = f"{path}.{k}" if path else k
        if k not in d1:
            print(f"Missing in first: {full_path}")
        elif k not in d2:
            print(f"Missing in second: {full_path}")
        elif isinstance(d1[k], dict) and isinstance(d2[k], dict):
            compare_dicts(d1[k], d2[k], full_path)
        elif d1[k] != d2[k]:
            print(f"Mismatch: {full_path} expected {d1[k]} got {d2[k]}")

compare_dicts({"A": {"B": 10}}, {"A": {"B": 15}})
# Expected: Mismatch: A.B expected 10 got 15
