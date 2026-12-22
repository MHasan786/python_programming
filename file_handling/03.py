# Append department name to an existing file

file_path = "file_handling/myinfo.txt"
department_name = "Department of Software Engineering."

with open(file_path, "a", encoding="utf-8") as file:
    file.write("\n" + department_name)

print("Department name successfully appended!")