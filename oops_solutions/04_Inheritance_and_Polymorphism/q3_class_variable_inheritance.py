# Problem 3: Class Variable Inheritance
# All derived classes share the parent class variable 'name'.

class Company:
    name = "TechCorp"

class HR(Company):
    pass

class IT(Company):
    pass

print(HR.name, IT.name)  # Expected: TechCorp TechCorp
