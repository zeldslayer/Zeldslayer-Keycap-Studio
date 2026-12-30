"""Public seams; four exact rational points on a genuinely quadratic ellipse."""
from fractions import Fraction as F
import pytest
from shapely.geometry import box
import zks_geometry as z

# Scale by 1552 to make the fourth rational vertex a terminating decimal.
P = [(F('4.4875'), F(2)), (F(6), F(2257,1552)),
     (F('7.5125'), F(2)), (F(6), F('4.1175'))]
S = 1552

def token(x):
    x = F(x)*S
    # All scaled fixture coordinates and radii have <=4 decimal places.
    n = x*10000
    assert n.denominator == 1
    return f'{n.numerator//10000}.{n.numerator%10000:04d}'

def drawing(order, flags):
    def point(i): return ' '.join(token(v) for v in P[i])
    path = 'M'+point(order[0])
    for i,large in zip(order[1:]+order[:1],flags):
        path += f' A{token(F("2.8721"))} {token(F("1.3055"))} 30 {large} 1 {point(i)}'
    return z.import_svg(f'<svg xmlns="http://www.w3.org/2000/svg" width="12mm" height="9mm" viewBox="0 0 18624 13968"><path d="{path} Z"/></svg>')

def test_C10_positive_four_vertices():
    d = drawing([0,1,2,3],[0,0,1,0])
    assert z.assess_containment(d,box(4.4760075,1.4070999,9.6190812,5.0625001)) == 'valid'
    assert z.assess_containment(d,box(4,1,9.6190810,6)) == 'outside'
    assert d.topology_status == 'unverified'
    assert d.analysis_error.total_bound_mm is None

@pytest.mark.parametrize('order,flags', [([0,2,1,3],[0,0,0,0]),([0,1,1,2,3],[0,0,0,1,0])],ids=['C10-crossed','C12-zero-chord'])
def test_noncyclic_or_degenerate(order,flags):
    try:
        d = drawing(order,flags)
    except z.GeometryError:
        return
    assert d.boundary_certificate is None
    assert d.topology_status == 'unverified'
    assert d.analysis_error.total_bound_mm is None
    assert z.assess_containment(d,box(-20,-20,20,20)) == 'uncertain'
