# Create a recursive function that calculates the factorial of a number.

def factorial(num):
    if num < 0:
        return "Factorial is not defined for negative numbers."
    if num == 0 or num == 1:
        return 1
    return num * factorial(num - 1)

num = int(input("Enter a number: "))
print(factorial(num))