# 9. Check whether a file exists using os.path.exists().
import os

path = "file_handling/myinfo.txt"

if os.path.exists(path):
    print("File exists.")
else:
    print("File dose not exists.")

# 10. Create a folder named PythonProjects.

folder_1 = os.mkdir("advanced_python")
folder_2 = os.mkdir("object_oriented_programming")

print("Folder_1 created!")
print("Folder_2 created!")