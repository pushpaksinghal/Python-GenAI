# Problem 6: List Comprehension Cleaner
# Remove null or empty strings using list comprehension.

data = ["Alex", "", "John", None, "Riya"]
clean = [item for item in data if item]
print(clean)  # Expected: ['Alex', 'John', 'Riya']
