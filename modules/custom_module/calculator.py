def add(x, y):
    return x + y

def sub(x, y):
    return x - y

def mul(x, y):
    return x * y

def div(x, y):
    if y == 0:
        return "canot divide by zero"
    else:
        return x / y

def mod(x, y):
    if y == 0:
         return "canot divide by zero"
    else:
        return x % y

if __name__ == "__main__":
    x = int(input("Enter first number: "))
    y = int(input("Enter second number: "))

    print("Addition: ", add(x, y))
    print("Subtraction: ", sub(x, y))
    print("Multiplication: ", mul(x, y))
    print("Division: ", div(x, y))
    print("Mod: ", mod(x, y))