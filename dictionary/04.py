# Problem 7: Print all dictionary keys using a loop.
# Problem 8: Print all dictionary values using a loop.


my_self = {
    "name" : "Muhammad Hasan",
    "age" : 21,
    "city" : "Piplan, Mianwali",
    "degree" : "BS Software Engineering"
}

for key in my_self:
    print("Keys: ",key)

for value in my_self.values():
    print("Values: ",value)

for items in my_self.items():
    print("items: ",items)