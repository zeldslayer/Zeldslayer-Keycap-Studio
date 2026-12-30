"""Diagnostic probes, not public-contract TDD tests."""
from fractions import Fraction as F
from decimal import Decimal, localcontext
import pytest
from zks_geometry.certification import _Q3, Uncertifiable
from zks_geometry.intervals import Interval, IntervalLimit, GRID, MAX_ABS
from test_audit_q3_v27 import BASE, drawing
from shapely.geometry import box
import zks_geometry as zks

def test_AC01():
    assert _Q3(F(2**4095)).a == 2**4095
    with pytest.raises(Uncertifiable): _Q3(F(2**4096))

def test_AC02():
    with pytest.raises(Uncertifiable): _Q3(F(2**2048))*_Q3(F(2**2048))

def test_AC03():
    with pytest.raises(Uncertifiable): _Q3(F(1,2**2048))*_Q3(F(1,2**2048))

def test_AC04():
    # Intermediate products exceed 4096 bits, final coefficients do not.
    n=2**4095
    assert (n*n).bit_length()==8191
    assert _Q3(F(n),F(n))*_Q3(F(0)) == _Q3(F(0))
    # Cross products of reciprocal rational coefficients cancel exactly.
    assert _Q3(F(n,3))*_Q3(F(3,n)) == _Q3(F(1))

def enclosed(a,b):
    # Independent exact oracle: sign of r+s sqrt(3) via squared magnitudes.
    def sign(r,s):
        if not s: return (r>0)-(r<0)
        if not r or (r>0)==(s>0): return (s>0)-(s<0)
        delta=r*r-3*s*s
        return ((delta>0)-(delta<0))*((r>0)-(r<0))
    i=_Q3(a,b).interval()
    assert sign(a-i.lo,b)>=0
    assert sign(i.hi-a,-b)>=0
    return i

def test_AC05():
    with localcontext() as c:
        c.prec=110
        a=F(str(Decimal(3).sqrt()))
    i=enclosed(a,F(-1))
    assert i.lo<=0<=i.hi

def test_AC06():
    for a,b in [(F(7,13),F(-11,17)),(F(-7,13),F(-11,17)),(F(-7,13),F(11,17))]: enclosed(a,b)

def test_AC07():
    for x in [F(-1,3),F(1,3),F(-1,GRID*10)]:
        i=Interval.of(x); assert i.lo<=x and x-i.lo<F(1,GRID)

def test_AC08():
    for x in [F(-1,3),F(1,3),F(1,GRID*10)]:
        i=Interval.of(x); assert i.hi>=x and i.hi-x<F(1,GRID)

def test_AC09():
    with pytest.raises(IntervalLimit): _Q3(F(MAX_ABS+1)).interval()
    for x in [F(1,10**100),F(-1,10**100)]:
        i=enclosed(x,F(0)); assert i.lo<=0<=i.hi

def test_AC10():
    # Public unsupported numeric token; geometry remains representable.
    path=BASE.replace('2.8721','2.8721'+'0'*49)
    d=drawing(path)
    assert zks.assess_containment(d,box(0,0,12,9))=='uncertain'
    assert d.analysis_error.total_bound_mm is None
