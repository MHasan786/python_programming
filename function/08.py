# Create a function that accepts any number of numbers and calculates their total.

def total_calculation(*numbers):
    total = sum(numbers)
    return total

print("Total: ",total_calculation(34,89,11,44,56,91,73))
print("Total: ",total_calculation(34,89,11,73))
