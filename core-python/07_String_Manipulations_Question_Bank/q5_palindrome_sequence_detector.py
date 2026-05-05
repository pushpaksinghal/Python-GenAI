# Problem 5: Palindrome Sequence Detector
# Detect IDs that read the same forward and backward.

def find_palindromes(id_list):
    return [id_ for id_ in id_list if id_ == id_[::-1]]

ids = ["ABA12", "1221", "XYZ"]
print(find_palindromes(ids))  # Expected: ['1221']
