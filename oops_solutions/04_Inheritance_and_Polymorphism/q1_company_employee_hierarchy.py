# Problem 1: Company Employee Hierarchy
# Employee base class; Manager inherits and adds bonus.

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    def total_salary(self):
        return self.salary + self.bonus

m = Manager("Riya", 60000, 10000)
print(m.total_salary())  # Expected: 70000
