# Problem 2: Dynamic Template Formatter
# Replace placeholders with actual customer data.

def format_template(template, data):
    return template.format(**data)

template = "Hello {name}, welcome to {city}!"
data = {"name": "Alex", "city": "Bengaluru"}
print(format_template(template, data))  # Expected: Hello Alex, welcome to Bengaluru!
