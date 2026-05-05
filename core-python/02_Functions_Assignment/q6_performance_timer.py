# Problem 6: Performance Timer
# Measure and print the execution time of a function.

import time

def measure_time(func):
    start = time.time()
    func()
    end = time.time()
    print(f"Execution time: {(end - start) * 1000:.4f} ms")

measure_time(lambda: sum(range(100000)))
