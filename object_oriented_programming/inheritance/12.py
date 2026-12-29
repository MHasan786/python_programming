# 14. Implement multiple inheritance using two parent classes.

class Length:
    def __init__(self, length):
        self.length = length
class Width:
    def __init__(self, width):
        self.width = width

class Rectangle(Length, Width):
    def __init__(self, length, width):
        Length.__init__(self, length)
        Width.__init__(self, width)

    def area(self):
        return self.length * self.width
    def perimeter(self):
        return 2 * (self.length + self.width)

    def display(self):
        print(f"Area: {self.area()}")
        print(f"Perimeter: {self.perimeter()}")

length = float(input("Enter length of rectangle: "))
width = float(input("Enter width of rectangle: "))
rec = Rectangle(length, width)
rec.display()