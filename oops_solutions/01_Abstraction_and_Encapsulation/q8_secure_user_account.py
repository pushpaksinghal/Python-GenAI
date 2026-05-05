# Problem 8: Secure User Account System
# Private __password with a verify_password() method.

class User:
    def __init__(self, username, password):
        self.username = username
        self.__password = password

    def verify_password(self, input_password):
        return self.__password == input_password

u = User("Alex", "secure123")
print(u.verify_password("secure123"))   # Expected: True
print(u.verify_password("wrongpass"))  # Expected: False
