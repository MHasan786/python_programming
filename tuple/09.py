# 2. Count how many even and odd numbers are in a tuple.

nums = (2,7,12,14,19,21,22,26,28,31,3,4)

even_count = 0
odd_count = 0
for num in nums:
    if num % 2 == 0:
        even_count += 1
    elif num % 2 != 0:
        odd_count += 1

print(f"Even numbers in this tuple: {even_count}\nOdd numbers in this tuple: {odd_count}")