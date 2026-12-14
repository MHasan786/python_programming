# Problem 12: Use dictionary comprehension to create a dictionary of numbers and their squares from 1 to 10.

squares = {
    number : number ** 2
    for number in range(1, 11)
}

print(squares)

square = {}

for num in range(1, 11):
    square[num] = num ** 2

print(square)