# Create a function that accepts multiple student details and displays them.

def student_details(**details):
    for key, value in details.items():
        print(f"{key} : {value}")

student_details(
    name="Muhammad Hassan",
    age=21,
    course="BS Software Engineering",
    city="Piplan",
    semester= 8
)