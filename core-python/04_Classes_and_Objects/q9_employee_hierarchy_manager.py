# Problem 9: Employee Hierarchy Manager
# Base class Employee and subclass Manager with inheritance.

class Employee:
    def __init__(self, name, department):
        self.name = name
        self.department = department

    def display(self):
        print(f"Employee: {self.name} | Department: {self.department}")

class Manager(Employee):
    def __init__(self, name, department, team_size):
        super().__init__(name, department)
        self.team_size = team_size

    def display(self):
        print(f"Manager: {self.name} | Department: {self.department} | Team Size: {self.team_size}")

m = Manager("Alex", "IT", 10)
m.display()  # Expected: Manager: Alex | Department: IT | Team Size: 10
