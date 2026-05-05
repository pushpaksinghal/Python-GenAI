# Problem 22: Rolling Metrics Calculation with Deque
# Compute rolling average after each value insertion.

from collections import deque

def rolling_averages(values, window):
    dq = deque(maxlen=window)
    averages = []
    for v in values:
        dq.append(v)
        averages.append(sum(dq) / len(dq))
    return averages

print(rolling_averages([10, 20, 30, 40], 3))  # Expected: [10.0, 15.0, 20.0, 30.0]
