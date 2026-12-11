# 9. Create two sets and find their union.
# 11. Find the difference between two sets.

s1 = {0,11,13,14,15,17,20}
s2 = {2,4,9,11,14,21,22}

union = s1 | s2
diff = s1 & s2
sub_set = s1 >= s2
super_set = s1 <= s2
print(union)
print(diff)
print(sub_set)
print(super_set)