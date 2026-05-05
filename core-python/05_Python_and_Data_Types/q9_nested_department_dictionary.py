# Problem 9: Nested dictionary of departments and employees; print by department.

company = {
    "Engineering": ["Alice", "Bob", "Charlie"],
    "HR": ["Diana", "Eve"],
    "Finance": ["Frank", "Grace"],
}

dept = input("Enter department name: ")
if dept in company:
    print(f"Employees in {dept}:")
    for emp in company[dept]:
        print(f"  - {emp}")
else:
    print("Department not found.")
