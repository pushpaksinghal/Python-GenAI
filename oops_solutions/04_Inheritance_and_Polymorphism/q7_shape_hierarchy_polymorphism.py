# Problem 7: Shape Hierarchy with Polymorphism
# Rectangle and Circle override area() and perimeter() from Shape.

import math

class Shape:
    def area(self): return 0
    def perimeter(self): return 0

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return round(math.pi * self.radius ** 2, 2)

    def perimeter(self):
        return round(2 * math.pi * self.radius, 2)

shapes = [Rectangle(10, 5), Circle(7)]
for s in shapes:
    print(s.area())  # Expected: 50, 153.94
