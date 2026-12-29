# 16. Implement method overriding using Animal, Dog, and Cat classes.

class Animal:
    def sound(self):
        print("Animals are barking.")

class Dog(Animal):
    def sound(self):
        print("Gao Gao Gao .........Gao")

class Cat(Animal):
    def sound(self):
        print("Meo Meo Meo ..........Meo")

dog = Dog()
cat = Cat()
dog.sound()
cat.sound()