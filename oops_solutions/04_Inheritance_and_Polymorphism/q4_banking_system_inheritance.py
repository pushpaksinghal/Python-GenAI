# Problem 4: Banking System with Inheritance
# Account base; SavingsAccount adds deposit and interest methods.

class Account:
    def __init__(self, holder, balance):
        self.holder = holder
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

class SavingsAccount(Account):
    INTEREST_RATE = 0.05

    def add_interest(self):
        self.balance += self.balance * self.INTEREST_RATE

s = SavingsAccount("Alex", 10000)
s.deposit(5000)
s.add_interest()
print(s.balance)  # Expected: 15750.0
