# Join two tuples together.
t1 = ("Apple","Banana","Carret")
t2 = ("Orange","Graps","Onion")

l1 = list(t1)
l2 = list(t2)

l3 = l1 + l2
t3 = tuple(l3)
print(t3)