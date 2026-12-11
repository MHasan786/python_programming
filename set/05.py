# 15. Find the square of each number in the set.

numbers = [1,3,5,7,9]

square = set()
for num in numbers:
    square.add(num ** 2)

print(square)