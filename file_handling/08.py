import csv 

with open("file_handling/info.csv", "r") as file:

    reader = csv.DictReader(file)

    for row in reader:
        print(row["Name"])
        print(row["Age"])
        print(row["City"])