# 13. Create a Person parent class and a Student child class.
class Person:
    def __init__(self,name, father_name, age, gender):
        self.name = name
        self.father_name = father_name
        self.age = age
        self.gender = gender
    def display(self):
        print(f"Name: {self.name}")
        print(f"Father_Name: {self.father_name}")
        print(f"Age: {self.age}")
        print(f"Gender: {self.gender}")
    
class Student(Person):
    def __init__(self, name, father_name, age, gender, school_name, id):
        super().__init__(name, father_name, age, gender)
        self.id = id
        self.school_name = school_name
    def display(self):
        print(f"ID: {self.id}")
        super().display()
        print(f"School_Name: {self.school_name}")
    
student = Student("Ali Noor", "Usman Anwar", 21, "Male", "Jinnah School", 11)
student.display()

        