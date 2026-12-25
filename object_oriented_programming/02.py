# 2. Create three student objects and display their information.

class Student:
    def __init__(self, name, fathe_name, age, city, collage):
        self.name = name
        self.father_name = fathe_name
        self.age = age
        self.city = city
        self.collage = collage
    def __str__(self):
        return (
            f"Name: {self.name}\n"
            f"Father Name: {self.father_name}\n"
            f"Age: {self.age}\n"
            f"City: {self.city}\n"
            f"College: {self.collage}\n"
        )

s1 = Student("Ali", "Zahoor", 22, "Bahawalpur", "Sadiq Public Collage Bwp")
s2 = Student("Usama", "Asad", 24, "Multan", "Muslim Collage Multan")
s3 = Student("Noman", "Raza", 19, "Karachi", "Govt Collage Karachi")
print("--------------------")
print(s1)
print("--------------------")
print(s2)
print("--------------------")
print(s3)        