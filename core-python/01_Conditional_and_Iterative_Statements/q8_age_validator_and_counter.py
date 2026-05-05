# Problem 8: Age Validator and Counter
# Count how many customers are above 18.

ages = [16, 21, 18, 25, 14]
count = 0

for age in ages:
    if age > 18:
        count += 1

print(f"Number of customers above 18: {count}")
