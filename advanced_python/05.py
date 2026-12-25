# Use filter() to select students who passed.

students = [
    {"name": "Hasan", "marks": 56},
    {"name": "Ali", "marks": 94},
    {"name": "Usamn", "marks": 33},
    {"name": "Hamza", "marks": 71},
    {"name": "Noor", "marks": 49},

]

pass_students = filter(lambda student: student["marks"] >= 50, students )

print(list(pass_students))