# Problem 2: Temperature Converter Class
# Convert temperatures between Celsius and Fahrenheit.

class Temperature:
    def to_celsius(self, f):
        return (f - 32) * 5 / 9

    def to_fahrenheit(self, c):
        return c * 9 / 5 + 32

t = Temperature()
print(t.to_fahrenheit(0))   # Expected: 32.0
print(t.to_celsius(100))    # Expected: 37.77...
