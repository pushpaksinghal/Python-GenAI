# Problem 8: Ordered Transaction Processor
# Store transactions preserving insertion order using OrderedDict.

from collections import OrderedDict

transactions = [("T1", 100), ("T2", 200), ("T3", 150)]
od = OrderedDict(transactions)
print(od)  # Expected: OrderedDict([('T1', 100), ('T2', 200), ('T3', 150)])
