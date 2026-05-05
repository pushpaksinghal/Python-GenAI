# Problem 23: Custom Function Profiler
# Decorator that logs how many times a function is invoked.

def track_calls(func):
    func.call_count = 0
    def wrapper(*args, **kwargs):
        func.call_count += 1
        result = func(*args, **kwargs)
        print(f"{func.__name__} called {func.call_count} times")
        return result
    return wrapper

@track_calls
def compute():
    pass

for _ in range(5):
    compute()
