# Problem 1: Tax Calculator
# Calculate net salary after tax deduction.

def calculate_net_salary(gross, tax_rate):
    tax = gross * (tax_rate / 100)
    return gross - tax

print(calculate_net_salary(50000, 10))  # Expected: 45000.0
