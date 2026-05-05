# Problem 12: Function Retry Wrapper
# Decorator that retries a function up to 3 times if it raises an exception.

import random

def retry(times=3):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    result = func(*args, **kwargs)
                    print(f"Attempt {attempt}: Success")
                    return result
                except Exception as e:
                    print(f"Attempt {attempt}: Failed - {e}")
            print("All attempts failed.")
        return wrapper
    return decorator

@retry(times=3)
def unstable():
    if random.random() < 0.7:
        raise ValueError("Random failure")
    return "Done"

unstable()
