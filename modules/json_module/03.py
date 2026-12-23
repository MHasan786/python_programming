import json

student = {
    "name": "Ali Hamza",
    "father_name": "Raza",
    "age": 24,
    "city": "Lahor"

}

with open("modules/json_module/student.txt", "w") as file:
    json.dump(student, file, indent=4)

print("Data saved successfully!")