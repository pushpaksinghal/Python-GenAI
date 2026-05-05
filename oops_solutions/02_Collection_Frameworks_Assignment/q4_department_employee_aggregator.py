# Problem 4: Department Employee Aggregator
# Group employees by department using defaultdict.

from collections import defaultdict

data = [("IT", "Alex"), ("HR", "Riya"), ("IT", "John")]
dept_map = defaultdict(list)
for dept, emp in data:
    dept_map[dept].append(emp)

print(dict(dept_map))  # Expected: {'IT': ['Alex', 'John'], 'HR': ['Riya']}
