# Problem 24: Nested Closure Counter
# Return a function that increments and returns an independent count.

def make_counter():
    count = 0
    def increment():
        nonlocal count
        count += 1
        return count
    return increment

counter1 = make_counter()
print(counter1())  # 1
print(counter1())  # 2
