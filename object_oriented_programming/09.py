# 8. Create a University class with a class variable.

class University:

    university = "BZUM"
    @classmethod
    def change_university(cls, new_name):
        cls.new_name = new_name

University.change_university("IUB")
print(University.new_name)