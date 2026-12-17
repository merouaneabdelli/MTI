
def calculate(x, y, op='sum'):
    for v in (x, y):
        
        if not isinstance(v, (int, float)) or isinstance(v, bool):
            raise TypeError(f"Invalid argument types - x: {type(x)}, y: {type(y)}")
    if op == 'diff':
        return x - y
    if op == 'mult':
        return x * y
    return x + y  


print(calculate(5, 3), calculate(2.5, 4, 'mult'), calculate(10, 0.5, 'diff'))
try:
    calculate("5", 3)
except TypeError as e:
    print("TypeError:", e)