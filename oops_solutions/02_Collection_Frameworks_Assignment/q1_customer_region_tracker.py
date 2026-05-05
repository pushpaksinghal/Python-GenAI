# Problem 1: Customer Region Tracker
# Return a sorted list of unique regions using sets.

regions = ["APAC", "EMEA", "AMER", "APAC"]
unique_sorted = sorted(set(regions))
print(unique_sorted)  # Expected: ['AMER', 'APAC', 'EMEA']
