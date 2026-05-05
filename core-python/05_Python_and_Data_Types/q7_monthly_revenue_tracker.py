# Problem 7: Dictionary of lists for monthly revenue per branch; find highest total.

revenue = {
    "Branch A": [10000, 12000, 11000],
    "Branch B": [8000,  9500,  10500],
    "Branch C": [13000, 14000, 12500],
}

totals = {branch: sum(months) for branch, months in revenue.items()}
top_branch = max(totals, key=totals.get)
print(f"Highest revenue branch: {top_branch} with total {totals[top_branch]}")
