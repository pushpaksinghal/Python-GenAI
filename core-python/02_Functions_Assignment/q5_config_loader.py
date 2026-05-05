# Problem 5: Config Loader
# Return the value for a key from config dict, or default if not found.

def load_config(config, key, default_value=None):
    return config.get(key, default_value)

print(load_config({"timeout": 10}, "timeout"))       # Expected: 10
print(load_config({"timeout": 10}, "retries", 3))    # Expected: 3
