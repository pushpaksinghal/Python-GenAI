# Problem 4: Calculate final price after discount.

product_name = input("Enter product name: ")
price = float(input("Enter price: "))
discount_rate = float(input("Enter discount rate (%): "))

discount = price * (discount_rate / 100)
final_price = price - discount
print(f"Product: {product_name} | Final Price: {final_price:.2f}")
