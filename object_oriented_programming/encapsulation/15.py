# 12. Implement getters and setters for student marks.

class Student:
    def __init__(self, marks):
        self.__marks = marks

    def get_marks(self):
        return self.__marks
    def set_marks(self, marks):
        if marks >= 0 and marks <= 100:
            self.__marks = marks
            print("Marks updated successfully!")
        else:
            print("Invalid marks! Enter marks between 0 and 100.")

student = Student(76)
print("Marks: ",student.get_marks())
student.set_marks(82)
print("Marks: ",student.get_marks())
        