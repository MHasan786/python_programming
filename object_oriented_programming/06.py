class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def average(self):
        return sum(self.marks) / len(self.marks)
    def __str__(self):
        return (
            f"Student Name: {self.name}\n"
            f"Average of marks: {self.average():.2f}"
        )

s = Student("Ali Hamza", [71, 62, 83])
print(s)
