import unittest

import aspectlib
from complexit import ComplexIt


class MyTestCase(unittest.TestCase):

    def test_stuff(self):
        @aspectlib.Aspect
        def mock_add(self, value):
            if value == 0:
                yield aspectlib.Return(0)
            else:
                yield aspectlib.Proceed

        with aspectlib.weave(ComplexIt.__add__, mock_add):
            a = ComplexIt(1, 2)
            b = ComplexIt(2, 2)
            c = ComplexIt(3, 4)
            self.assertEqual(a.__add__(b), c)
            self.assertEqual(a.__add__(0), 0)


if __name__ == '__main__':
    unittest.main()