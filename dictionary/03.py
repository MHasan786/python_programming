# Problem 2: Create a dictionary containing five subjects and their marks.
# Problem 9: Calculate the total and average marks of five subjects.

subjects = dict(PF = 73, OOP = 65, DS = 81, DB = 51, OS = 49)
print(subjects)
total = 0

for marks in subjects.values():
    total += marks
print("Total: ",total,"/500")