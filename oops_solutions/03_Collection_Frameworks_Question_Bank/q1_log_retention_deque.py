# Problem 1: Log Retention Analyzer using Deque
# Maintain latest 1000 log entries; old entries auto-discarded.

from collections import deque

logs = deque(maxlen=5)  # Using 5 for demo; set to 1000 in production
for i in range(1, 8):
    logs.append(f"Log{i}")

print(list(logs))  # Keeps only the last 5 logs
