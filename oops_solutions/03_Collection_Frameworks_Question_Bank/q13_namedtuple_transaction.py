# Problem 13: Tuple-Based Transaction Record
# Use namedtuple for immutable transaction records.

from collections import namedtuple

Transaction = namedtuple("Transaction", ["id", "amount", "time"])
t = Transaction(id=1, amount=500, time="10:00")
print(t)                # Named access
print(t.id, t[1])      # Both indexed and named access work
