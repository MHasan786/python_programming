# Create a lambda function to calculate the cube of a number.

cube = lambda x : x ** 3

x = int(input("Enter the value of x: "))
print("Cube of x: ", cube(x))