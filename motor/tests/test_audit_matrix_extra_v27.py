"""Independent geometric fixtures at the public import/Guard seams."""
from fractions import Fraction as F

from shapely.geometry import box
import zks_geometry as z


def drawing(path, transform=''):
    return z.import_svg(f'<svg xmlns="http://www.w3.org/2000/svg" width="12mm" height="9mm" viewBox="0 0 12 9"><path {transform} d="{path}"/></svg>')


def check_unverified(d):
    assert d.topology_status == 'unverified'
    assert d.analysis_error.total_bound_mm is None


def test_B05b_distinct_centers():
    # Circle radius 5: first minor sweep chord (0,0)->(6,0)
    # has center (3,4); second (6,0)->(6,6) has center (2,3).
    # Both centers are on the left of their directed chords.
    for center, endpoints in [((3,4), ((0,0),(6,0))), ((2,3), ((6,0),(6,6)))]:
        assert all(sum((x-y)**2 for x,y in zip(p,center)) == 25 for p in endpoints)
    d = drawing('M0 0 A5 5 30 0 1 6 0 A5 5 30 0 1 6 6 A5 5 30 0 1 0 0 Z')
    check_unverified(d)
    assert d.boundary_certificate is None
    assert z.assess_containment(d, box(-20,-20,20,20)) == 'uncertain'


def test_B07b_nearly_collinear_exact_circle():
    # Pythagorean construction: (n²-1)²+(2n)²=(n²+1)².
    # Three exact points, two short minor arcs and one major closing arc.
    n = 1000
    r = n*n+1
    assert (n*n-1)**2+(2*n)**2 == r*r
    # Sagitta / radius = 2/1000001, nonzero.
    assert F(2,r) < F(1,100000)
    d = drawing('M999999 -2000 A1000001 1000001 30 0 1 1000001 0 A1000001 1000001 30 0 1 999999 2000 A1000001 1000001 30 1 1 999999 -2000 Z', 'transform="scale(0.000001)"')
    check_unverified(d)
    assert z.assess_containment(d, box(-1.000002,-1.000002,1.000002,1.000002)) == 'valid'
    assert z.assess_containment(d, box(-1,-2,2,2)) == 'outside'


def test_B12b_rational_45_positive():
    # Image of unit circle under [[4,1],[1,4]], translated by (6,4).
    # Eigenvalues 5,3; support radius sqrt(17) on both coordinate axes.
    assert F('4.1231056')**2 < 17 < F('4.1231057')**2
    d = drawing('M7 8 A5 3 45 0 1 2 3 A3 5 135 0 1 5 0 A5 3 225 0 1 10 5 A3 5 315 0 1 7 8 Z')
    check_unverified(d)
    assert z.assess_containment(d, box(1.8768943,-.1231057,10.1231057,8.1231057)) == 'valid'
    assert z.assess_containment(d, box(1.8768945,-1,11,9)) == 'outside'


def test_B12b_rational_45_negative():
    # Apply [[4,1],[1,4]] to B05b: radii become 25,15;
    # centers become (16,19) and (11,14), necessarily distinct.
    d = drawing('M0 0 A25 15 45 0 1 24 6 A25 15 45 0 1 30 30 A25 15 45 0 1 0 0 Z')
    check_unverified(d)
    assert d.boundary_certificate is None
    assert z.assess_containment(d, box(-100,-100,100,100)) == 'uncertain'
