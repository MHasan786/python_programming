# Find the second-largest number in a list.

nums = [22,44,65,13,90,101,253]
largest = float("-inf")
second_large = float("-inf")

for num in nums:
    if num > largest:
        second_large = largest
        largest = num
    elif num > second_large and num != largest:
        second_large = num


print(second_large)