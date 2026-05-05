# Problem 22: Memoized Factorial Performance Analyzer
# Compare memoized vs non-memoized factorial performance.

import time
from functools import lru_cache

@lru_cache(maxsize=None)
def factorial_memoized(n):
    if n <= 1:
        return 1
    return n * factorial_memoized(n - 1)

def factorial_plain(n):
    if n <= 1:
        return 1
    return n * factorial_plain(n - 1)

start = time.perf_counter()
for _ in range(10000): factorial_plain(10)
plain_time = time.perf_counter() - start

start = time.perf_counter()
for _ in range(10000): factorial_memoized(10)
memo_time = time.perf_counter() - start

ratio = (plain_time - memo_time) / plain_time * 100
print(f"Memoized function executed {ratio:.0f}% faster")
