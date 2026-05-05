# Problem 4: Data Normalizer
# Return all names in lowercase and stripped of spaces.

def normalize_names(name_list):
    return [name.strip().lower() for name in name_list]

print(normalize_names([" John ", "MARY", " Alex "]))  # Expected: ['john', 'mary', 'alex']
