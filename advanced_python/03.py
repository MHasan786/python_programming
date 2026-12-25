# Create a generator that produces numbers from 1 to 20.

def numbers():
    for n in range(1, 21):
        yield n

for number in numbers():
    print(number)