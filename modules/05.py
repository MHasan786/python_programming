# Use the math module to calculate the area of a circle using a radius provided by the user.

from math import pi

rad = float(input("Enter radius here: "))

area_of_circule = pi * rad ** 2
round = round(area_of_circule, 3)

print("Area of circule: ",round)