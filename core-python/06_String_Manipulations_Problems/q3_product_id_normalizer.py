# Problem 3: Product ID Normalizer
# Standardize all IDs to uppercase in the format PROD-XXX.

def normalize_ids(id_list):
    return [pid.upper().replace("_", "-") for pid in id_list]

ids = ["prod-001", "PROD_002", "prod-003"]
print(normalize_ids(ids))  # Expected: ['PROD-001', 'PROD-002', 'PROD-003']
