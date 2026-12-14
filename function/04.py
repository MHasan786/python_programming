# Create a function that checks whether a number is even or odd.

num = int(input("Enter a number: "))

def even_odd(num):
    if num % 2 == 0:
        print("Number is even: ",num)
    else:
        print("Number is odd: ",num)

even_odd(num)
