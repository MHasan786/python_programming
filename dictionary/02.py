# Problem 1: Create a dictionary containing your name, age, city and degree. Print all values.
# Problem 3: Access the name and age from a student dictionary.
# Problem 4: Add a new key called semester to a student dictionary.
# Problem 5: Update the age of a person from 20 to 22.
# Problem 6: Remove a key using pop().

my_self = {
    "name" : "Muhammad Hasan",
    "age" : 21,
    "city" : "Piplan, Mianwali",
    "degree" : "BS Software Engineering"
}

my_self.update(semester = 8,age = 23)
my_self.pop("degree")
print(my_self.keys())
print(my_self.values())
print(my_self["name"])
print(my_self.get("age"))
print(my_self.items())