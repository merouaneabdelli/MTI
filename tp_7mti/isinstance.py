
int_1, str_1, list_1 = 7, "Learn Python", [2, 4, 8]
print(isinstance(int_1, int), isinstance(int_1, str), isinstance(str_1, str))
print(isinstance(list_1, int), isinstance(list_1, list))
print(isinstance(int_1, (list, str, int)), isinstance(list_1, (str, tuple)))


class Test1:
    a = 6


testInstance = Test1()
print(isinstance(testInstance, Test1))
print(isinstance(testInstance, (list, tuple)))
print(isinstance(testInstance, (list, tuple, Test1)))