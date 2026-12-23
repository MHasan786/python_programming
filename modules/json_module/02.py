import json

student = '{"name": "Hasan", "age": 22, "city": "Bahawalpur"}'

convert_dic = json.loads(student)

print(convert_dic)
print(type(convert_dic))