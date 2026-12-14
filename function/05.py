# Student Information
# Create a function that accepts:
# - Name
# - Age
# - City
# - Degree
# # Display all student information

name = input("Enter your name : ")
age = int(input("Enter age: "))
city = input("Enter city here: ")
degree = input("Enter your degree: ")

def student_information(name, age, city, degree):
    print("Name: ",name)
    print("Age: ",age)
    print("City: ",city)
    print("Degree: ",degree)

student_information(name, age, city, degree)