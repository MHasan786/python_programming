# 3. Create a Car class with brand, model, and color.

class Car:
    def __init__(self, brand, model, color):
        self.brand = brand
        self.model = model
        self.color = color
    def __str__(self):
        return(
            f"Brand: {self.brand}\n"
            f"Model: {self.model}\n"
            f"Color: {self.color}"
        )

car1 = Car("Honda Civic", "2019", "White")
print(car1)
        