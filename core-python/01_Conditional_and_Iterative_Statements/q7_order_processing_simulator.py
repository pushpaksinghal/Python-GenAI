# Problem 7: Order Processing Simulator
# Loop through orders and stop when a 'Failed' status is encountered.

orders = ["Pending", "Processing", "Delivered", "Failed", "Pending"]

for status in orders:
    if status == "Failed":
        print("Processing stopped due to Failed status.")
        break
    print(f"Processing order: {status}")
