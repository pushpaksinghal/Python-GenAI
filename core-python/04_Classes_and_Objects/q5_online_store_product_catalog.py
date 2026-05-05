# Problem 5: Online Store Product Catalog
# Manage product inventory with add_stock and sell methods.

class Product:
    def __init__(self, name, stock):
        self.name = name
        self.stock = stock

    def add_stock(self, quantity):
        self.stock += quantity

    def sell(self, quantity):
        if quantity > self.stock:
            print("Not enough stock")
        else:
            self.stock -= quantity

p = Product("Laptop", 5)
p.sell(2)
print(p.stock)  # Expected: 3
