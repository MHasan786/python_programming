# Calculate the sum from 1 to N

num = int(input("Enter number: "))
sum = 0
for n in range(1 , num + 1):
    sum += n
print("Sum of N numbers: ",sum)