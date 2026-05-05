# Problem 5: Employee Skill Mapping
# Reverse employee-skill mapping using defaultdict(list).

from collections import defaultdict

emp_skills = {"Alex": ["Python", "SQL"], "Neha": ["SQL"], "Sam": ["Python"]}
skill_map = defaultdict(list)
for emp, skills in emp_skills.items():
    for skill in skills:
        skill_map[skill].append(emp)

print(dict(skill_map))
# Expected: {'Python': ['Alex', 'Sam'], 'SQL': ['Alex', 'Neha']}
