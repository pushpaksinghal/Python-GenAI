# Problem 14: Lambda-Based Sorting Utility
# Sort employee dictionaries by salary in descending order.

employees = [{"name": "A", "salary": 60000}, {"name": "B", "salary": 80000}]
sorted_employees = sorted(employees, key=lambda x: x["salary"], reverse=True)
print(sorted_employees)
