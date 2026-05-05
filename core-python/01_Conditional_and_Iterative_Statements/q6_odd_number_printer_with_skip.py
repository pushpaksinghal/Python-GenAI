# Problem 6: Odd Number Printer with Skip
# Print odd numbers between 1 and 30, skipping multiples of 5.

for num in range(1, 31):
    if num % 2 == 0:
        continue
    if num % 5 == 0:
        continue
    print(num)
