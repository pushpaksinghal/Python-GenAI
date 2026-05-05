# Problem 7: Category-Wise Sales Aggregator
# Return total sales per category from (category, amount) tuples.

def aggregate_sales(records):
    totals = {}
    for category, amount in records:
        totals[category] = totals.get(category, 0) + amount
    return totals

data = [("Electronics", 1000), ("Furniture", 2000), ("Electronics", 1500)]
print(aggregate_sales(data))  # Expected: {'Electronics': 2500, 'Furniture': 2000}
