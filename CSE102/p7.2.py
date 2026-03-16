# Date: 16/03/2026
# 7.2 Rectangle Class

class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width
    def area(self):
        return self.length * self.width
    def perimeter(self):
        return 2 * (self.length + self.width)
    def display(self):
        print(f"\n=== Rectangle ===")
        print(f"Length: {self.length}")
        print(f"Width: {self.width}")
        print(f"Area: {self.area()}")
        print(f"Perimeter: {self.perimeter()}")

length = float(input("Enter length: "))
width = float(input("Enter width: "))
rect = Rectangle(length, width)
rect.display()
