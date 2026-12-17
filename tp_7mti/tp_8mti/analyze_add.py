import functools
import inspect

import complexit
from complexit import ComplexIt


def analyze(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("Method:", func.__name__, inspect.signature(func))
        print("Arguments:", args, kwargs)
        print("Types:", [type(v).__name__ for v in args])
        result = func(*args, **kwargs)
        print("Result:", repr(result))
        return result  # without this, a + b would give None
    return wrapper


ComplexIt.__add__ = analyze(ComplexIt.__add__)

if __name__ == '__main__':
    a, b = ComplexIt(1, 5), ComplexIt(3, 2)
    c = a + b

    print("\n--- Reflection on module complexit ---")
    print("Classes:", [n for n, _ in inspect.getmembers(complexit, inspect.isclass)])
    print("Methods:", [n for n, v in vars(ComplexIt).items() if callable(v)])
    print("Attributes of c:", vars(c))
    print("Bases:", ComplexIt.__bases__)
    print(isinstance(c, ComplexIt), type(c), callable(c))