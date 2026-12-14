# Create a function that accepts three numbers and returns the largest number.

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

def max_number(a, b, c):
    return max(a, b, c)

largest = max_number(a, b, c)
print("Largest number is: ",largest)