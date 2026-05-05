# Problem 13: Partial Function for Fixed Parameters
# Use functools.partial to predefine parameters of an existing function.

from functools import partial

def multiply(a, b):
    return a * b

times_two = partial(multiply, b=2)
print(times_two(5))  # Expected: 10
