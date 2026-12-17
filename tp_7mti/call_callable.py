
class Product:
    def __init__(self):
        print("Instance Created")

    def __call__(self, a, b):
        print(a * b)


ans = Product()
ans(10, 20)
num = 10
print(callable(str), callable(len), callable(list), callable(num))


class student:
    def greet(self):
        print("Hello there")

    def __call__(self):
        print('Hello, I am a student.')


std = student()
print("Is student instance callable?", callable(std))
print(std())