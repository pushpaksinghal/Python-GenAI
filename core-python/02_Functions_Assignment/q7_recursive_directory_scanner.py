# Problem 7: Recursive Directory Scanner
# Recursively list all file names in a directory.

import os

def scan_directory(path):
    file_list = []
    for entry in os.listdir(path):
        full_path = os.path.join(path, entry)
        if os.path.isdir(full_path):
            file_list.extend(scan_directory(full_path))
        else:
            file_list.append(full_path)
    return file_list

# Example usage (update path as needed):
# print(scan_directory("/project/logs"))
print(scan_directory("."))
