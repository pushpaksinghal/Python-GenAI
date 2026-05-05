# Problem 30: Round Robin Load Balancer
# Distribute requests across servers using deque rotation.

from collections import deque

def round_robin(servers, num_requests):
    dq = deque(servers)
    assignments = []
    for _ in range(num_requests):
        assignments.append(dq[0])
        dq.rotate(-1)
    return assignments

print(round_robin(["S1", "S2", "S3"], 5))
# Expected: ['S1', 'S2', 'S3', 'S1', 'S2']
