# Problem 20: Recursive Path Finder
# Recursively list all file paths from a nested dictionary tree.

def find_paths(tree, prefix=""):
    for key, value in tree.items():
        path = f"{prefix}/{key}" if prefix else key
        if value is None:
            print(path)
        else:
            find_paths(value, path)

tree = {"root": {"data": {"file.txt": None}, "log": {"error.log": None}}}
find_paths(tree)
