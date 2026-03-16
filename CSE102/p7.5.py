# Date: 16/03/2026
# 7.5 Circle Class

import math

class Circle:
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return math.pi * self.radius ** 2
    def circumference(self):
        return 2 * math.pi * self.radius
    def display(self):
        print(f"\n=== Circle ===")
        print(f"Radius: {self.radius}u")
        print(f"Area: {self.area():.2f}sq.u")
        print(f"Circumference: {self.circumference():.2f}u")

radius = float(input("Enter radius: "))
circle = Circle(radius)
circle.display()
