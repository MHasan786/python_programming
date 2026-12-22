# Use the OS module to:
# - Display the current directory.
# - List its contents.
# - Check whether main.py exists.

import os

files = os.listdir()
folder = os.mkdir("os")

print(os.getcwd())
print(files)
print(folder)