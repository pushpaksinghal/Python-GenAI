# Problem 4: Higher-Order Function for Data Validation
# Apply a validation rule to multiple inputs and return True only if all pass.

def validate_all(rule, inputs):
    return all(rule(i) for i in inputs)

print(validate_all(str.isnumeric, ["123", "456", "78A"]))  # Expected: False
print(validate_all(str.isnumeric, ["123", "456", "789"]))  # Expected: True
