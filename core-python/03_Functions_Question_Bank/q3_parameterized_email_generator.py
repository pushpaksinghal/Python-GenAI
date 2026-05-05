# Problem 3: Parameterized Email Generator
# Generate a personalized onboarding email using function parameters.

def generate_email(name, department, joining_date):
    return f"Dear {name}, welcome to {department}. Your joining date is {joining_date}."

print(generate_email("Neha", "Engineering", "2025-11-10"))
