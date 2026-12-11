# 2. Create a set containing duplicate numbers and observe the result.
# 4. Add one element using add().
# 5. Add multiple elements using update().
# 6. Remove an element using remove().
# 7. Remove a possibly missing element using discard().

num = {1,3,4,5,4,6,7,3,8,9,10,11,10}

num.add(12)
num.update([13,15,17,19,2])
num.remove(17)
num.discard(3)
print(num)