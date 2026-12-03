# Count vowels in a sentence

string = (input("Enter a string: "))

count = 0

for char in string:
    if char in "AaEeIiOoUu":
        count += 1

print(count)

