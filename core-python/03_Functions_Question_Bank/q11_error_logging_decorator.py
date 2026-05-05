# Problem 11: Error Logging Decorator
# Catch and log exceptions to a file while keeping the program running.

def error_logger(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            with open("error.log", "a") as f:
                f.write(f"Error in {func.__name__}: {e}\n")
            print(f"Error Logged: {e}")
    return wrapper

@error_logger
def divide(a, b):
    return a / b

divide(10, 0)
divide(10, 2)
