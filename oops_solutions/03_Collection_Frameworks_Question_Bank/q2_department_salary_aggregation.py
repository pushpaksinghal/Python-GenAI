# Problem 2: Department-Wise Salary Aggregation
# Sum salaries per department using defaultdict(int).

from collections import defaultdict

records = [("IT", 5000), ("HR", 3000), ("IT", 4000)]
salary_map = defaultdict(int)
for dept, salary in records:
    salary_map[dept] += salary

print(dict(salary_map))  # Expected: {'IT': 9000, 'HR': 3000}
