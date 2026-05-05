# Problem 9: Compound Interest Calculator
# Calculate compound interest year by year using a while loop.

principal = float(input("Enter principal amount: "))
rate = float(input("Enter annual interest rate (%): "))
years = int(input("Enter number of years: "))

year = 1
while year <= years:
    principal *= (1 + rate / 100)
    print(f"Year {year}: {round(principal, 2)}")
    year += 1
