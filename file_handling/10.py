import csv

with open("file_handling/student.txt", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)