"""Public resource-limit controls and closely spaced distinct centers."""
from math import atan2,isqrt
from fractions import Fraction as F
import pytest
import zks_geometry as z
from shapely.geometry import box
from test_audit_arc_edges_v27 import drawing,unverified,refused


def test_Q11_nearby_distinct_circle_centers():
    # Two radius-r circles share P1=(r,0). Their centers are (0,0)
    # and (2,2000), separated by about 0.002 mm after scaling.
    # P2=(2,r+2000) lies on the second, not the first. The original
    # first chord selects the first center; the second selects the second.
    r=1000001; p1=(r,0); c2=(2,2000); p2=(2,r+2000)
    assert (p1[0]-c2[0])**2+(p1[1]-c2[1])**2==r*r
    assert (p2[0]-c2[0])**2+(p2[1]-c2[1])**2==r*r
    assert sum(x*x for x in p2)!=r*r
    assert F(sum(x*x for x in c2),r*r)<F(1,100000)
    refused(f'M0 {-r} A{r} {r} 30 0 1 {r} 0 A{r} {r} 30 0 1 {p2[0]} {p2[1]} A{r} {r} 30 0 1 0 {-r} Z',transform='transform="scale(0.000001)"')


def exact_circle_ring(count):
    # Product of four primes 1 mod 4 gives >65 lattice points on the circle.
    # Enumerate exact integer points; atan2 is only used to order well-separated
    # points. Exact cross products below independently verify strict order.
    r=5*13*17*29
    pts=set()
    for x in range(-r,r+1):
        y=isqrt(r*r-x*x)
        if x*x+y*y==r*r:
            pts.update(((x,y),(x,-y)))
    ordered=sorted(pts,key=lambda p:atan2(p[1],p[0]))
    assert len(ordered)>=count
    P=[ordered[i*len(ordered)//count] for i in range(count)]
    assert len(set(P))==count
    for p,q in zip(P,P[1:]+P[:1]):
        assert p[0]*q[1]-p[1]*q[0]>0
        assert all((q[0]-p[0])*(v[1]-p[1])-(q[1]-p[1])*(v[0]-p[0])>0 for v in P if v not in (p,q))
    point=lambda p:f'{p[0]} {p[1]}'
    return 'M'+point(P[0])+''.join(f' A{r} {r} 30 0 1 {point(p)}' for p in P[1:]+P[:1])+' Z', F(r,10000)


@pytest.mark.parametrize('count',[64,65])
def test_Q23_arc_count_limit_with_positive_control(count):
    path,r=exact_circle_ring(count)
    opts={'transform':'transform="scale(0.0001)"'}
    if count==65:
        refused(path,**opts)
    else:
        d=drawing(path,**opts); unverified(d)
        q=float(r)
        assert z.assess_containment(d,box(-q-1e-6,-q-1e-6,q+1e-6,q+1e-6))=='valid'
        assert z.assess_containment(d,box(-q+1e-6,-q-1e-6,q+1e-6,q+1e-6))=='outside'
