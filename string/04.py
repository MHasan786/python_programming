# Count uppercase and lowercase letters
text = (input("Enter a string: "))

count_upper = 0
count_lower = 0

for char in text:
    if char.isupper():
        count_upper += 1
    elif char.islower():
        count_lower += 1
count_total = count_upper + count_lower
print(f"Upper char in text is: {count_upper}\nLower char in text is: {count_lower}\nTotal char is: {count_total}")