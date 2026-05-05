# Problem 3: Read-only Configuration Class
# Private __version with only a getter method.

class Config:
    def __init__(self, version):
        self.__version = version

    def get_version(self):
        return self.__version

c = Config("v1.2.3")
print(c.get_version())  # Expected: v1.2.3
