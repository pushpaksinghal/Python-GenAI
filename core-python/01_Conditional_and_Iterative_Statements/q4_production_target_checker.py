# Problem 4: Production Target Checker
# Print days where production was below the target of 100 units.

production = [120, 95, 110, 80]
target = 100

for i, units in enumerate(production, start=1):
    if units < target:
        print(f"Day {i}: {units} units (below target)")
