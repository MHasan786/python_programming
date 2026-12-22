# Create a file named myinfo.txt.
# 2. Write your name, age, and university into a file.

file = open("myinfo.txt", "w")

wrrite_file = file.write(f"Name: Muhammad Hasan.\nAge: 21.\nUniversity: IUB")
print(wrrite_file)

file.close()