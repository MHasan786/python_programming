# Create a recursive function that generates Fibonacci numbers.

def fibonacci(num):
    if num <= 1:
        return num
    return fibonacci(num - 1) + fibonacci(num - 2)

for num in range(11):
    print(fibonacci(num), end=" ")