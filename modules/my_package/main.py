from package import calculator as cl
from package import greeting as gt

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))

print(cl.add(x, y))
print(cl.sub(x, y))
print(cl.mul(x, y))
print(cl.div(x, y))

print(gt.welcome(name="Muhammad Hasan"))
print(gt.goodbye(name="Muhammad Rafy"))