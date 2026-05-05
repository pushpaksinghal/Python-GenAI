# Problem 10: Function Overloading Simulator
# Single function that behaves differently based on argument type and count.

def calc(*args):
    if len(args) == 2:
        a, b = args
        if isinstance(a, int) and isinstance(b, int):
            return a + b
        elif isinstance(a, str) and isinstance(b, int):
            return a * b
    return "Unsupported operation"

print(calc(2, 3))       # Expected: 5
print(calc("Hi", 3))   # Expected: HiHiHi
