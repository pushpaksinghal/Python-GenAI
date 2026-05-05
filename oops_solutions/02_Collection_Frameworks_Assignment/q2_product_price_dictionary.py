# Problem 2: Product Price Dictionary
# Map product names to prices using zip().

products = ["Laptop", "Phone", "Tablet"]
prices   = [70000, 30000, 25000]
price_dict = dict(zip(products, prices))
print(price_dict)  # Expected: {'Laptop': 70000, 'Phone': 30000, 'Tablet': 25000}
