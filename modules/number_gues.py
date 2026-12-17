import random

number = random.randint(1,100)
guess_num = int(input("Enter a number: "))

if guess_num == number:
    print("Congratulations! Correct guess.")
else:
    print("Wrong guess!")
    print("The correct number was:", number)