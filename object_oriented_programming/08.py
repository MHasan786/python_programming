# 7. Create an Employee class using a constructor.

class Employee:
    def __init__(self):
        self.id = int(input("Enter employee id: "))
        self.name = input("Enter employee name: ")
        self.gender = input("Enter gender Male/Female/Others: ")
        self.phone = input("Enter contact number: ")
        self.email = input("Enter email id: ")
        self.address = input("Enter complete address: ")
    def __str__(self):
        return (
            f"\n----- Account Details -----"
            f"\nEmployee_ID: {self.id}"
            f"\nEmployee_Name: {self.name}"
            f"\nGender: {self.gender}"
            f"\nContact_No: {self.phone}"
            f"\nEmail_ID: {self.email}"
            f"\nAddress: {self.address}"
        )

employee = Employee()
print(employee)