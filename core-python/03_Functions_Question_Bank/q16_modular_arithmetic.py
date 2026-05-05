# Problem 16: Modular Arithmetic Utility
# Reusable arithmetic functions returning results modulo n.

def mod_add(a, b, n):
    return (a + b) % n

def mod_sub(a, b, n):
    return (a - b) % n

def mod_mul(a, b, n):
    return (a * b) % n

print(mod_add(7, 8, 5))   # Expected: 0
print(mod_sub(10, 3, 4))  # Expected: 3
