# 3. Read the complete content of a file.
# 4. Read only the first line of a file.
# 5. Read all lines using readlines().

file = open("myinfo.txt", "r")

# read_file = file.read()
# print(read_file)
line1 = file.readline()
line2 = file.readline()
line3 = file.readline()

print(line1)
print(line2)
print(line3)

file.close()
