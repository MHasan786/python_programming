# Problem 13: Create a dictionary containing only even numbers from 1 to 20.

numbers = {}

for num in range(1, 21):
    if num % 2 == 0:
        numbers[num] = num

print(numbers)