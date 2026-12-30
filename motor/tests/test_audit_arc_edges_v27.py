"""Public characterization of arc selection, diameters and fallback routes."""
from fractions import Fraction as F
from math import lcm
from itertools import product
from decimal import Decimal, localcontext
import pytest
from shapely.geometry import box
import zks_geometry as z
from test_audit_q3_v27 import BASE


def drawing(path, rule='nonzero', transform='', viewbox='0 0 12 9', extra=''):
    return z.import_svg(f'<svg xmlns="http://www.w3.org/2000/svg" width="12mm" height="9mm" viewBox="{viewbox}"><path fill-rule="{rule}" {transform} d="{path}"/>{extra}</svg>')


def unverified(d):
    assert d.topology_status == 'unverified'
    assert d.analysis_error.total_bound_mm is None


def refused(path, **kwargs):
    try:
        d = drawing(path, **kwargs)
    except z.GeometryError:
        return
    unverified(d)
    assert d.boundary_certificate is None
    assert z.assess_containment(d, box(-100,-100,100,100)) == 'uncertain'


@pytest.mark.parametrize('rule', ['nonzero','evenodd'])
@pytest.mark.parametrize('large', [0,1])
def test_D09_three_arc_diameter_conservative(rule,large):
    # Exact circle, first chord is a diameter; remaining two arcs are quarters.
    # Both large flags describe the same semicircle. Ring support is not promised.
    refused(f'M-5 0 A5 5 30 {large} 1 5 0 A5 5 30 0 1 0 5 A5 5 30 0 1 -5 0 Z',rule=rule)


@pytest.mark.parametrize('rule', ['nonzero','evenodd'])
def test_D09_two_arc_diameter_supported_separately(rule):
    d=drawing('M-5 0 A5 5 30 0 1 5 0 A5 5 30 1 1 -5 0 Z',rule)
    unverified(d)
    assert z.assess_containment(d,box(-5.000001,-5.000001,5.000001,5.000001))=='valid'
    assert z.assess_containment(d,box(-5.000001,-4.999999,5.000001,5.000001))=='outside'


@pytest.mark.parametrize('sign', [-1,1])
@pytest.mark.parametrize('correct', [True,False])
@pytest.mark.parametrize('rule', ['nonzero','evenodd'])
def test_D10_nearly_diametral_circle(sign,correct,rule):
    # Pythagorean circle. Angular distance from diameter is 2 atan(1/1000).
    # Positive y requires a major first arc for sweep=1; negative y a minor arc.
    n=1000; r=n*n+1
    assert (n*n-1)**2+(2*n)**2==r*r
    large=int(sign>0) if correct else int(sign<0)
    path=f'M{-r} 0 A{r} {r} 30 {large} 1 {n*n-1} {sign*2*n} A{r} {r} 30 0 1 0 {r} A{r} {r} 30 0 1 {-r} 0 Z'
    opts={'rule':rule,'transform':'transform="scale(0.000001)"'}
    if not correct:
        refused(path,**opts)
    else:
        d=drawing(path,**opts); unverified(d)
        assert z.assess_containment(d,box(-1.000002,-1.000002,1.000002,1.000002))=='valid'
        assert z.assess_containment(d,box(-2,-1,2,2))=='outside'


def quadratic_near_diameter(side):
    # Independent exact construction in coordinates centered at (b*d/c,d).
    # r=13,s=3, theta=30: a=129,c=49,b=40 sqrt(3), det=1521.
    # t=2mn/(m²+n²), u=(n²-m²)/(m²+n²), t²+u²=1.
    r,s,a,c,det=13,3,129,49,1521
    m,n=5,109; N=m*m+n*n
    t,u=F(side*2*m*n,N),F(n*n-m*m,N)
    d=7*t; h=F(39,7)*u
    V=F(3774264,28*N)
    assert t*t+u*u==1 and V*V==a-F(4800,49)*t*t
    y=(F(det,c)*d+39*V)/a
    # Horizontal roots +/-h and positive vertical root y. The irrational
    # coefficient cancels on y=0 or x=0 after expansion of the conic.
    assert c*h*h+F(det,c)*d*d==det
    assert a*y*y-2*F(det,c)*d*y-c*h*h==0
    # Translate by (6,2), scale to integer SVG coordinates; physical units unchanged.
    k=lcm(h.denominator,y.denominator)
    P=[(6-h,F(2)),(6+h,F(2)),(F(6),2+y)]
    assert all((v*k).denominator==1 for p in P for v in p)
    assert k*max(abs(v) for p in P for v in p)<10**9 and 13*k<10**9
    # Compute chord-side signs independently at 60 decimal digits.
    with localcontext() as ctx:
        ctx.prec=60
        dec=lambda q: Decimal(q.numerator)/Decimal(q.denominator)
        cx=Decimal(6)+Decimal(40)*Decimal(3).sqrt()*dec(d)/49
        cy=Decimal(2)+dec(d)
        center=(cx,cy)
        sides=[]
        for p,q in zip(P,P[1:]+P[:1]):
            sides.append(dec(q[0]-p[0])*(cy-dec(p[1]))-dec(q[1]-p[1])*(cx-dec(p[0])))
        flags=tuple(int(x<0) for x in sides)
        assert all(abs(x)>Decimal('.01') for x in sides)
        assert flags[0]==int(side<0)
        limits=(cx-Decimal(a).sqrt(),cy-7,cx+Decimal(a).sqrt(),cy+7)
    def path(flags):
        point=lambda p:' '.join(str(int(v*k)) for v in p)
        return 'M'+point(P[0])+''.join(f' A{r*k} {s*k} 30 {f} 1 {point(p)}' for f,p in zip(flags,P[1:]+P[:1]))+' Z'
    return path,flags,limits,f'0 0 {12*k} {9*k}'


@pytest.mark.parametrize('correct',[True,False])
@pytest.mark.parametrize('side',[-1,1])
def test_D10_non_circular_quadratic_near_diameter(correct,side):
    path,flags,limits,vb=quadratic_near_diameter(side)
    if not correct:
        refused(path((1-flags[0],*flags[1:])),viewbox=vb)
        return
    d=drawing(path(flags),viewbox=vb); unverified(d)
    a,b,c,e=map(float,limits)
    assert z.assess_containment(d,box(a-1e-6,b-1e-6,c+1e-6,e+1e-6))=='valid'
    assert z.assess_containment(d,box(a-1e-6,b-1e-6,c+1e-6,e-1e-6))=='outside'


@pytest.mark.parametrize('rule',['nonzero','evenodd'])
def test_D11_reversed_orientation_and_sweep(rule):
    d=drawing('M4.4875 2 A2.8721 1.3055 30 0 0 6 4.1175 A2.8721 1.3055 30 1 0 7.5125 2 A2.8721 1.3055 30 0 0 4.4875 2 Z',rule)
    unverified(d)
    assert z.assess_containment(d,box(4.4760075,1.4070999,9.6190812,5.0625001))=='valid'
    assert z.assess_containment(d,box(4,1,9.6190810,6))=='outside'


@pytest.mark.parametrize('rule',['nonzero','evenodd'])
@pytest.mark.parametrize('path',[BASE+' '+BASE,BASE.replace(' Z',' L4.4875 2 Z'),BASE.replace('30 1 1','30 1 0')],ids=['duplicate_subpath','mixed_command','mixed_sweep'])
def test_D12_no_fallback_for_unsupported_ring(path,rule):
    refused(path,rule=rule)


@pytest.mark.parametrize('rule',['nonzero','evenodd'])
def test_D12_multiple_elements_no_ring_certificate(rule):
    refused(BASE,rule=rule,extra='<circle cx="10" cy="7" r="1"/>')


@pytest.mark.parametrize('rule',['nonzero','evenodd'])
def test_D09_non_circular_two_arc_diameter(rule):
    # r=13,s=3, theta=30: y support=7 and horizontal semidiameter=39/7.
    # Scaling all lexical coordinates by 7 gives exact integer endpoints.
    d=drawing('M-39 0 A91 21 30 0 1 39 0 A91 21 30 1 1 -39 0 Z',rule,viewbox='0 0 84 63')
    unverified(d)
    assert z.assess_containment(d,box(-12,-7.000001,12,7.000001))=='valid'
    assert z.assess_containment(d,box(-12,-6.999999,12,7.000001))=='outside'


@pytest.mark.parametrize('rule',['nonzero','evenodd'])
@pytest.mark.parametrize('flags',list(product((0,1),repeat=4)))
def test_four_vertex_flags_and_fill(rule,flags):
    # Exact four-vertex conic from C10. Expanded here to cover all 16 flag
    # choices per rule; the sole correct tuple follows one full positive lap.
    from test_audit_cyclic_extra_v27 import P,token
    points=[' '.join(token(v) for v in p) for p in P]
    path='M'+points[0]+''.join(f' A{token(F("2.8721"))} {token(F("1.3055"))} 30 {f} 1 {p}' for f,p in zip(flags,points[1:]+points[:1]))+' Z'
    if flags!=(0,0,1,0):
        refused(path,rule=rule,viewbox='0 0 18624 13968')
    else:
        d=drawing(path,rule,viewbox='0 0 18624 13968'); unverified(d)
        assert z.assess_containment(d,box(4.4760075,1.4070999,9.6190812,5.0625001))=='valid'
        assert z.assess_containment(d,box(4,1,9.6190810,6))=='outside'
