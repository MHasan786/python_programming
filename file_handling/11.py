# 13. Create a JSON file containing five student records.

import json

student = [
    {
        "id": 1,
        "name": "Hasan",
        "age": 22,
        "degree": "Software Engineering",
        "marks": 86
    },
    {
        "id": 2,
        "name": "Ali",
        "age": 21,
        "degree": "Computer Science",
        "marks": 73
    },
    {
        "id": 3,
        "name": "Ahmed",
        "age": 23,
        "degree": "Information Technology",
        "marks": 58
    },
    {
        "id": 4,
        "name": "Usman",
        "age": 20,
        "degree": "Software Engineering",
        "marks": 92
    },
    {
        "id": 5,
        "name": "Hassan",
        "age": 22,
        "degree": "Computer Science",
        "marks": 49
    }
]

with open("file_handling/student.json", "w") as file:
    json.dump(student, file, indent=4)

print("Record save successfully!")