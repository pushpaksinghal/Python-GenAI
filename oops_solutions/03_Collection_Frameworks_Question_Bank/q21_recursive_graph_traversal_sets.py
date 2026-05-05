# Problem 21: Recursive Graph Traversal Using Dict of Sets
# DFS traversal on a network represented as dict of sets.

def dfs(graph, node, visited=None):
    if visited is None:
        visited = []
    visited.append(node)
    for neighbor in graph.get(node, set()):
        if neighbor not in visited:
            dfs(graph, neighbor, visited)
    return visited

graph = {
    "ServerA": {"ServerB", "ServerC"},
    "ServerB": {"ServerD"},
    "ServerC": set(),
    "ServerD": set()
}
print(dfs(graph, "ServerA"))
