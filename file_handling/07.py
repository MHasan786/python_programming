import csv

with open("file_handling/info.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)