# Problem 9: Employee Data Serializer
# Convert list of tuples to list of dicts using comprehension.

data = [("Alex", "IT"), ("Riya", "HR")]
serialized = [{"name": name, "department": dept} for name, dept in data]
print(serialized)
# Expected: [{'name': 'Alex', 'department': 'IT'}, {'name': 'Riya', 'department': 'HR'}]
