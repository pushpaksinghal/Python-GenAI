# Problem 19: Configuration Change Tracker
# Detect keys added, removed, and modified between two configs.

def track_changes(old, new):
    old_keys = set(old)
    new_keys = set(new)
    added    = new_keys - old_keys
    removed  = old_keys - new_keys
    modified = {k for k in old_keys & new_keys if old[k] != new[k]}

    if added:    print(f"Added: {', '.join(str(k) for k in added)}")
    if removed:  print(f"Removed: {', '.join(str(k) for k in removed)}")
    if modified: print(f"Modified: {', '.join(str(k) for k in modified)}")

track_changes({"A": 1, "B": 2}, {"A": 2, "C": 3})
# Expected: Added: C, Removed: B, Modified: A
