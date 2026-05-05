# Problem 15: Rotating Customer Queue
# Simulate agent rotation using deque.rotate().

from collections import deque

agents = deque(["Alex", "Sam", "Neha"])
agents.rotate(1)  # Rotate right by 1
print(list(agents))  # Expected: ['Neha', 'Alex', 'Sam']
