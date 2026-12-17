
a, b, c, d = 12, 13.57, True, 12 + 3j
for v in (a, b, c, d):
    print(type(v))
mystr, mylist, mytuple = 'Salam Alykom!', [1, 2, 3, 4, 5, 6, 7], (80, 'TD', 15, 'Cours')
for v in (mystr, mylist, mytuple):
    print(type(v))
my_tuple, my_dict = (10, 'Hello', 45, 'Hi'), {1: 'One', 2: 'Two', 3: 'Three'}
if type(my_tuple) is not type(my_dict):
    print("Both variables have different object types.")
else:
    print("Same Object type")