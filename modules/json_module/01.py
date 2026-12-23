import json

student = {
    "name": "Ali Hamza",
    "father_name": "Raza",
    "age": 24,
    "city": "Lahor"

}

convert_json = json.dumps(student)
type = type(convert_json)
print(convert_json,)