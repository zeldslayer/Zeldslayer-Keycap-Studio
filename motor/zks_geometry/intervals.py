"""Small outward-rounded rational intervals for the independent SVG proof.

Fixed grid and magnitude cap bound intermediate
sizes; failure is inconclusive, never an approximate certificate.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from math import factorial, isqrt

GRID = 10**36
MAX_ABS = 10**60


class IntervalLimit(ValueError):
    pass


@dataclass(frozen=True)
class Interval:
    lo: F
    hi: F

    def __post_init__(self):
        lo, hi = F(self.lo), F(self.hi)
        if lo > hi or max(abs(lo), abs(hi)) > MAX_ABS:
            raise IntervalLimit('Intervalo fuera de presupuesto')
        # // floors even for negative values; -floor(-x) is ceil(x).
        object.__setattr__(self, 'lo', F((lo*GRID).__floor__(), GRID))
        object.__setattr__(self, 'hi', F(-(-hi*GRID).__floor__(), GRID))

    @staticmethod
    def of(value):
        return value if isinstance(value, Interval) else Interval(value, value)

    @property
    def mid(self):
        return (self.lo+self.hi)/2

    def __add__(self, other):
        other = self.of(other)
        return Interval(self.lo+other.lo, self.hi+other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-self.of(other))

    def __rsub__(self, other):
        return self.of(other) + (-self)

    def __mul__(self, other):
        other = self.of(other)
        products = [a*b for a in (self.lo, self.hi) for b in (other.lo, other.hi)]
        return Interval(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.of(other)
        if other.lo <= 0 <= other.hi:
            raise IntervalLimit('División por intervalo que contiene cero')
        values = [a/b for a in (self.lo,self.hi) for b in (other.lo,other.hi)]
        return Interval(min(values),max(values))

    def square(self):
        lo = 0 if self.lo <= 0 <= self.hi else min(self.lo**2,self.hi**2)
        return Interval(lo,max(self.lo**2,self.hi**2))

    def sqrt(self):
        if self.lo < 0:
            raise IntervalLimit('Raíz de intervalo con extremo negativo')
        lo,hi = self.lo*GRID**2,self.hi*GRID**2
        a,b = isqrt(lo.numerator//lo.denominator),isqrt(hi.numerator//hi.denominator)
        if b*b < hi: b += 1
        return Interval(F(a,GRID),F(b,GRID))


def _atan_reciprocal(n):
    # Alternating arctan series: true value between two consecutive sums.
    s = sum(F((-1)**k, (2*k+1)*n**(2*k+1)) for k in range(32))
    return Interval(s, s+F(1, 65*n**65))


@lru_cache(maxsize=1)
def _pi():
    return 16*_atan_reciprocal(5)-4*_atan_reciprocal(239)


@lru_cache(maxsize=128)
def sin_cos_degrees(angle):
    """Enclose exact sin/cos of a rational degree angle without libm."""
    q, remainder = divmod(F(angle) % 360, 90)
    if not remainder:
        s, c = Interval(0, 0), Interval(1, 1)
    else:
        x = _pi()*(remainder/180)
        if x.lo < 0 or x.hi > 2:
            raise IntervalLimit('Argumento trigonométrico fuera de prueba')
        # Taylor through degree 47 (sin) / 46 (cos); omitted degree 47
        # for cos is zero. Lagrange remainder <= 2**48/48! for both.
        z = x*x
        def series(offset):
            p = Interval(0, 0)
            for k in reversed(range(24)):
                p = p*z + F((-1)**k, factorial(2*k+offset))
            return p*x if offset else p
        error = F(2**48, factorial(48))
        pad = Interval(-error, error)
        s, c = series(1)+pad, series(0)+pad
    return ((s,c),(c,-s),(-s,-c),(-c,s))[int(q)]
