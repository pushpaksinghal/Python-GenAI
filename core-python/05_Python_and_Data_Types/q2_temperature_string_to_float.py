# Problem 2: Convert temperature string to float, print Celsius and Fahrenheit.

temp_str = input("Enter temperature in Celsius: ")
celsius = float(temp_str)
fahrenheit = celsius * 9 / 5 + 32
print(f"Celsius: {celsius}")
print(f"Fahrenheit: {fahrenheit}")
