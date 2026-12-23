# 7. Count the number of lines in a file.
# 8. Count the number of words in a file.

file = open("file_handling/myinfo.txt", "r")

# count_lines = file.readlines()
count_words = file.read().split()

# print("Total number of lines: ",len(count_lines))
print("Total number of words: ",len(count_words))

file.close()