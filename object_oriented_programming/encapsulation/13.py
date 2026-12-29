class Car:
    def __init__(self, brand, model, color):
        self.__brand = brand
        self.model = model
        self.color = color
    def full_name(self):
        return f"{self.brand} {self.model}"
    def get_brand(self):
        return self.__brand + "?"
class ElectricCar(Car):
    def __init__(self, brand, model, color, battery_size):
        super().__init__(brand, model, color)
        self.battery_size = battery_size

my_car = ElectricCar("Tesla", "Model S", "Metal Gray", "85KWH")
# print(my_car.brand, my_car.model, my_car.color, my_car.battery_size)
# print(my_car.full_name())
print(my_car.get_brand())