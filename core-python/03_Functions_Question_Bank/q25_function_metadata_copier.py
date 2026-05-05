# Problem 25: Function Metadata Copier
# Decorator that preserves original function name and docstring.

from functools import wraps

def preserve_meta(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

@preserve_meta
def greet():
    """Say hello."""
    pass

print(greet.__name__)  # Expected: greet
print(greet.__doc__)   # Expected: Say hello.
