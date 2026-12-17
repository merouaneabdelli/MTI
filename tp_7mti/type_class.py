
a = type('Test', (object,), dict(x='Hello', y=10, z='World'))
print(type(a))
print(vars(a))