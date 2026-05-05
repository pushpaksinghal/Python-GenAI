# Problem 9: Recursive Fibonacci Memoizer
# Recursive Fibonacci with memoization to avoid redundant computations.

cache = {}

def fibo(n):
    if n in cache:
        return cache[n]
    if n <= 1:
        return n
    cache[n] = fibo(n - 1) + fibo(n - 2)
    return cache[n]

print(fibo(10))  # Expected: 55
