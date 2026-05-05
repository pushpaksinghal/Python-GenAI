# Problem 6: Dynamic Argument Aggregator
# Accept *args and return (total, average, count).

def aggregate(*args):
    total = sum(args)
    count = len(args)
    avg = total / count if count else 0
    return (total, avg, count)

print(aggregate(10, 20, 30, 40))  # Expected: (100, 25.0, 4)
