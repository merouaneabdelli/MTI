import unittest
from complexit import ComplexIt


class ComplexTestCase(unittest.TestCase):
    """Tests for complexit.py"""

    def setUp(self):
        self.a = ComplexIt(1, 2)
        self.b = ComplexIt(2, 2)

    def test_addition(self):
        c = ComplexIt(3, 4)
        self.assertEqual(self.a + self.b, c)
        self.assertNotEqual(self.a + self.b, 0)
        self.assertTrue(self.a + self.b == c)

    def test_subtraction(self):
        self.assertEqual(self.a - self.b, ComplexIt(-1, 0))

    def test_multiplication(self):
        self.assertEqual(self.a * self.b, ComplexIt(-2, 6))

    def test_division(self):
        self.assertEqual(self.a / self.b, ComplexIt(0.75, 0.25))

    def test_abs(self):
        self.assertEqual(abs(ComplexIt(3, 4)), 5)

    def test_negation(self):
        self.assertEqual(-self.a, ComplexIt(-1, -2))

    def test_text(self):
        self.assertEqual(str(self.a), '(1, 2)')
        self.assertEqual(repr(self.a), 'ComplexIt(1, 2)')

    def test_power(self):
        with self.assertRaises(NotImplementedError):
            self.a ** 2

    def test_comparison(self):
        self.assertIsNone(self.a > self.b)


if __name__ == '__main__':
    unittest.main()