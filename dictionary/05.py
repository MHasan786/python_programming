# Problem 10: Check whether a particular key exists in a dictionary.

my_self = {
    "name" : "Muhammad Hasan",
    "age" : 21,
    "city" : "Piplan, Mianwali",
    "degree" : "BS Software Engineering"
}

input_key = input("Enter a key: ")

if input_key in my_self:
    print("Key exists in the dictionary.")
else:
    print("Key does not exist in the dictionary.") 