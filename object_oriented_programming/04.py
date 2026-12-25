# 4. Create a Rectangle class with methods to calculate area and perimeter.

class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width
    def area(self):
        return self.length * self.width
    def perimeter(self):
        return 2 * (self.length + self.width)
    def __str__(self):
        return (
            f"Area of Rectangle: {self.area()}\n"
            f"Perimeter of Rectangle: {self.perimeter()}"
        )

r1 = Rectangle(6, 9)
print(r1)