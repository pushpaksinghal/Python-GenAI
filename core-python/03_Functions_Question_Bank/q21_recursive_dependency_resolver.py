# Problem 21: Recursive Dependency Resolver
# Resolve and print installation order of dependencies.

def resolve(pkg, deps, visited, order):
    if pkg in visited:
        return
    visited.add(pkg)
    for dep in deps.get(pkg, []):
        resolve(dep, deps, visited, order)
    order.append(pkg)

deps = {"A": ["B", "C"], "B": ["D"], "C": [], "D": []}
visited = set()
order = []
resolve("A", deps, visited, order)
print(" -> ".join(order))  # Expected: D -> B -> C -> A
