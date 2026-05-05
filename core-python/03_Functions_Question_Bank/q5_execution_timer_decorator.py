# Problem 5: Function Execution Timer Decorator
# Decorator that prints execution time without altering function output.

import time

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Execution Time: {end - start:.3f}s")
        return result
    return wrapper

@timer
def process_data():
    total = sum(range(1000000))
    return total

process_data()
