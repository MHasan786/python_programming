# 5. Create a Calculator class with addition, subtraction, multiplication, and division methods.

class Calculator:
    def __init__(self):
        self.num1 = float(input("Enter first number: "))
        self.num2 = float(input("Enter second number: "))
        self.symbol = input("Enter symbol + - x /: ")
    def calculator(self):
        if self.symbol == "+":
            return f"Addition: {self.num1 + self.num2}"
        elif self.symbol == "-":
            return f"Subtraction: {self.num1 - self.num2}"
        elif self.symbol == "x":
            return f"Multiplication: {self.num1 * self.num2}"
        elif self.symbol == "/":
            if self.num2 == 0:
                return "Cannot divided by zero."
            else:
                result = self.num1 / self.num2
                return f"Division: {round(result, 2)}"
        else:
            return "Invalid operator!"
    def __str__(self):
        return (
            f"Calculator: {self.calculator()}"
        )

calc = Calculator()
print(calc)