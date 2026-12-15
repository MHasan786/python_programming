# Create a function that accepts a list of numbers and returns the average.

numbers = [34,89,11,44,56,91,73]

def avrage(numbers):
    avg = sum(numbers) / len(numbers)
    return avg

round = round(avrage(numbers), 2)
print("Avarage of Number in list: ",round)