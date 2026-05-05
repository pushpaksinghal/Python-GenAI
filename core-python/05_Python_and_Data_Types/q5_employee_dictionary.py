# Problem 5: Dictionary for employee data; retrieve by ID.

employees = {
    101: {"name": "Alex", "salary": 60000},
    102: {"name": "Riya", "salary": 75000},
    103: {"name": "Sam",  "salary": 50000},
}

emp_id = int(input("Enter employee ID: "))
if emp_id in employees:
    print(employees[emp_id])
else:
    print("Employee not found.")
