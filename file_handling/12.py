# 14. Read JSON data and calculate the average marks.

import json

with open("file_handling/student.json", "r") as file:
    students = json.load(file)

    total = 0
    for student in students:
        total += student["marks"]

    average = total / len(students)

    print("Average Marks:", average)
