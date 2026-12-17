
class A:
    pass


A.x = 1
a = A()
a.y = 2
print("Attributes of class A:", vars(A))
print("Attributes of instance a:", vars(a))


def init(self):
    self.x = 1


class A:
    pass


setattr(A, '__init__', init)
print(A().x)


def test():
    return "Test old code"


print(test())
test.__code__ = (lambda: "Test new code").__code__
print(test())