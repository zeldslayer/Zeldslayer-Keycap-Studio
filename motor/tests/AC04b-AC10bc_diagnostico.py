"""Diagnostic instrumentation; no production changes. AC10c is fault injection."""
from fractions import Fraction as F
import random
import pytest
from shapely.geometry import box
import zks_geometry as z
from zks_geometry import certification as c
from test_audit_q3_v27 import BASE, drawing

def bits(v):
    return max(v.numerator.bit_length(), v.denominator.bit_length())

def test_AC04b(monkeypatch):
    original = F.__mul__
    products = []
    def tracked(self, other):
        result = original(self, other)
        if isinstance(result, F): products.append(bits(result))
        return result
    monkeypatch.setattr(F, '__mul__', tracked)
    n = F(2**4095)
    with pytest.raises(c.Uncertifiable):
        c._Q3(n)*c._Q3(n)
    assert max(products) == 8191
    print('AC04b: maximum observed Fraction product:', max(products))

def test_AC10b(monkeypatch):
    original = c._Q3.__post_init__
    peaks = []
    def tracked(self):
        peaks.append(max(bits(F(self.a)), bits(F(self.b))))
        return original(self)
    monkeypatch.setattr(c._Q3, '__post_init__', tracked)
    rng = random.Random(42)
    for _ in range(100):
        def token(x): return x + ''.join(str(rng.randrange(10)) for _ in range(47-len(x)))
        p = BASE
        for x in ('2.8721','1.3055','4.4875','7.5125','4.1175'):
            p = p.replace(x, token(x))
        d = drawing(p)
        assert z.assess_containment(d, box(0,0,12,9)) == 'uncertain'
        assert d.analysis_error.total_bound_mm is None
    assert peaks
    print('AC10b: 100 SVGs; peak coefficient bits:', max(peaks), '; over budget:', sum(n>4096 for n in peaks))

def test_AC10c(monkeypatch):
    assert z.assess_containment(drawing(BASE), box(0,0,12,9)) == 'valid'
    original = c._Q3.__post_init__
    failures = []
    def inject(self):
        # Trigger the actual constructor guard, not a fabricated exception.
        oversized = object.__new__(c._Q3)
        object.__setattr__(oversized, 'a', F(2**4096))
        object.__setattr__(oversized, 'b', F(0))
        failures.append(1)
        original(oversized)
    monkeypatch.setattr(c._Q3, '__post_init__', inject)
    d = drawing(BASE)
    assert failures
    assert z.assess_containment(d, box(0,0,12,9)) == 'uncertain'
    assert d.analysis_error.total_bound_mm is None
    print('AC10c: actual guard triggered by injected oversized coefficient')
