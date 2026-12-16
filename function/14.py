# Use filter() and lambda to extract even numbers from a list.

numbers = [34,89,11,44,56,91,73]

even = list(filter(lambda x : x % 2 == 0, numbers))

print(even)