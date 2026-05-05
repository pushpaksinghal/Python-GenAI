# Problem 5: Configuration Merge Tool
# Merge multiple config dicts; later values override earlier ones.

def merge_configs(*configs):
    merged = {}
    for config in configs:
        merged.update(config)
    return merged

result = merge_configs({"timeout": 10}, {"timeout": 20, "debug": True})
print(result)  # Expected: {'timeout': 20, 'debug': True}
