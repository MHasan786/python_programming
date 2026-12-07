# Convert a tuple of numbers into a list and add another number.

nums = (13,24,30,44,55,66)

nums_list = list(nums)

nums_list.extend([60,70])
print(nums_list)