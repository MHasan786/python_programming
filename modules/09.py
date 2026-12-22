import os

path = "modules/custom_module"

if os.path.isfile(path):
    print("This is file.")
elif os.path.isdir(path):
    print("This is folder.")
else:
    print("File dose not exisit.")