# Problem 7: Case-Insensitive Dictionary
# Dictionary subclass treating keys case-insensitively.

class CaseInsensitiveDict(dict):
    def __setitem__(self, key, value):
        super().__setitem__(key.lower(), value)

    def __getitem__(self, key):
        return super().__getitem__(key.lower())

    def __contains__(self, key):
        return super().__contains__(key.lower())

headers = CaseInsensitiveDict()
headers["Content-Type"] = "application/json"
print(headers["content-type"])  # Expected: application/json
print(headers["Content-Type"] == headers["content-type"])  # Expected: True
