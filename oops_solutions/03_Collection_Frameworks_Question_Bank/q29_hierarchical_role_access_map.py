# Problem 29: Hierarchical Role Access Map
# Resolve full permissions for each role using DFS through dict of sets.

def resolve_permissions(roles, role, visited=None):
    if visited is None:
        visited = set()
    permissions = set()
    for item in roles.get(role, set()):
        if item not in visited:
            visited.add(item)
            permissions.add(item)
            permissions |= resolve_permissions(roles, item, visited)
    return permissions

roles = {"Admin": {"User"}, "User": {"Read"}, "Read": set()}
for role in roles:
    print(f"{role}: {resolve_permissions(roles, role)}")
