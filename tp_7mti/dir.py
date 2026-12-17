
import random

print(dir(random))
number = [1, 2, 3]
print(dir(number))
print("dict :", dir({'a': 1}))
print("float:", dir(3.5))
print("empty:", dir())


class Student:
    def __init__(self, x):
        return self.x


print(dir(Student))


class Student:
    def __init__(self, x):
        return self.x

    def __dir__(self):
        return [10, 20, 30]



s = Student.__new__(Student)
print(dir(s))