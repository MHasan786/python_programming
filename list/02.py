# Create a list of ten numbers and print the first element.
# Print the last element using negative indexing.
# Print the first three elements using slicing.
# Print the list in reverse order.
# Change the second element of a list to 100.
# Add a new element using append().
# Count how many times the number 10 appears in a list.

num = [2,4,6,8,10,12,14,16,18,20,10,23,10]

num.append(22)
num.insert(5, 44)
count = num.count(10)
num[1] = 100
print(num[0])
print(num[-1])
print(num[0:3])
print(num[::-1])
print(num)
print(count)