from math import sqrt


class ComplexIt(object):
    def __init__(self, real, imag=0.0):
        self.real, self.imag = real, imag

    def __add__(self, other):
        return ComplexIt(self.real + other.real, self.imag + other.imag)

    def __sub__(self, other):
        return ComplexIt(self.real - other.real, self.imag - other.imag)

    def __mul__(self, other):
        return ComplexIt(self.real * other.real - self.imag * other.imag,
                         self.imag * other.real + self.real * other.imag)

    def __truediv__(self, other):
        sr, si, orr, oi = self.real, self.imag, other.real, other.imag
        r = float(orr**2 + oi**2)
        return ComplexIt((sr*orr + si*oi) / r, (si*orr - sr*oi) / r)

    def __abs__(self):
        return sqrt(self.real**2 + self.imag**2)

    def __neg__(self):
        return ComplexIt(-self.real, -self.imag)

    def __eq__(self, other):
        return self.real == other.real and self.imag == other.imag

    def __ne__(self, other):
        return not self.__eq__(other)

    def __str__(self):
        return '(%g, %g)' % (self.real, self.imag)

    def __repr__(self):
        return 'ComplexIt' + str(self)

    def __pow__(self, power):
        raise NotImplementedError('self**power is not yet impl. for ComplexIt')

    def _illegal(self, op):
        print('illegal operation "%s" for ComplexIt numbers' % op)

    def __gt__(self, other): self._illegal('>')
    def __ge__(self, other): self._illegal('>=')
    def __lt__(self, other): self._illegal('<')
    def __le__(self, other): self._illegal('<=')


if __name__ == '__main__':
    a = ComplexIt(1, 5)
    b = ComplexIt(3, 2)
    for v in (a, b, a + b, a - b, a * b, a / b):
        print(v)
    print(a <= b)
    x = a + 4.5
    y = a + ComplexIt(4.5, 0)
    print(x, y, x == y)