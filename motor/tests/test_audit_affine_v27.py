"""Public affine support tests, independent Decimal reference from ellipse axes."""
from decimal import Decimal as D, localcontext
import pytest
from shapely.geometry import box, Polygon
import zks_geometry as z
from test_audit_q3_v27 import BASE
from test_audit_arc_edges_v27 import drawing, unverified, refused

# Explicit forward affine maps: x'=a*x+b*y+e, y'=c*x+d*y+f.
# SVG composition order specified independently, not parsed by the oracle.
CASES=[
    ('Q01','translate(2 -1)',('1','0','0','1','2','-1')),
    ('Q02','rotate(30)',('sqrt3/2','-.5','.5','sqrt3/2','0','0')),
    ('Q03','scale(2 .5)',('2','0','0','.5','0','0')),
    ('Q04','matrix(1 .25 .5 1 0 0)',('1','.5','.25','1','0','0')),
    ('Q05','matrix(-1 0 0 1 12 0)',('-1','0','0','1','12','0')),
    ('Q06','translate(3 -2) scale(2 .5) rotate(90)',('0','-2','.5','0','3','-2')),
    ('Q06-nested','matrix(1 0 0 1 3 -2)',('0','-2','.5','0','3','-2')),
]


def oracle(matrix):
    # A point on the ellipse is C + r*(cos30,sin30)*cos(t)
    # + s*(-sin30,cos30)*sin(t). Each linear projection is a sinusoid.
    with localcontext() as ctx:
        ctx.prec=65
        root=D(3).sqrt(); cos=root/2; sin=D('.5')
        a,b,c,d,e,f=(cos if x=='sqrt3/2' else D(x) for x in matrix)
        x,y=D(6)+D('.6048')*root,D('3.2348')
        r,s=D('2.8721'),D('1.3055')
        X,Y=a*x+b*y+e,c*x+d*y+f
        hx=((r*(a*cos+b*sin))**2+(s*(-a*sin+b*cos))**2).sqrt()
        hy=((r*(c*cos+d*sin))**2+(s*(-c*sin+d*cos))**2).sqrt()
        return X-hx,Y-hy,X+hx,Y+hy


@pytest.mark.parametrize('case,transform,matrix',CASES,ids=[row[0] for row in CASES])
def test_affine_support_and_small_overflow(case,transform,matrix):
    if case=='Q06-nested':
        source=f'<svg xmlns="http://www.w3.org/2000/svg" width="12mm" height="9mm" viewBox="0 0 12 9"><g transform="{transform}"><path transform="scale(2 .5) rotate(90)" d="{BASE}"/></g></svg>'
        d=z.import_svg(source)
    else:
        d=drawing(BASE,transform=f'transform="{transform}"')
    unverified(d)
    x0,y0,x1,y1=map(float,oracle(matrix)); pad=1e-7
    assert z.assess_containment(d,box(x0-pad,y0-pad,x1+pad,y1+pad))=='valid'
    for gap in [1e-4,1e-7]:
        # Independent positive margins at three walls and one proven overflow.
        assert z.assess_containment(d,box(x0-pad,y0-pad,x1-gap,y1+pad))=='outside'
        assert z.assess_containment(d,box(x0-pad,y0+gap,x1+pad,y1+pad))=='outside'


def test_Q09_exact_tangent_at_zero():
    # y_min=1.4071, exact decimal. Translation makes the tangent exactly
    # representable by the GEOS safe-region boundary y=0.
    d=drawing(BASE,transform='transform="translate(0 -1.4071)"')
    unverified(d)
    assert z.assess_containment(d,box(0,-1e-7,12,9))=='valid'
    assert z.assess_containment(d,box(0,1e-7,12,9))=='outside'
    assert z.assess_containment(d,box(0,0,12,9))=='uncertain'


@pytest.mark.parametrize('transform',['scale(0 1)','matrix(1 2 2 4 0 0)','scale(1 0) rotate(30)'])
def test_Q22_singular_rejected(transform):
    with pytest.raises(z.GeometryError):
        drawing(BASE,transform=f'transform="{transform}"')


def test_oblique_support_after_shear():
    # Sheared ellipse; safe region is a parallelogram A(rectangle), so
    # membership is equivalent to the original independent axis bounds.
    d=drawing(BASE,transform='transform="matrix(1 .25 .5 1 0 0)"'); unverified(d)
    def region(x1):
        return Polygon([(x+.5*y,.25*x+y) for x,y in [(4,1),(x1,1),(x1,6),(4,6)]])
    assert z.assess_containment(d,region(9.6190812))=='valid'
    assert z.assess_containment(d,region(9.6190810))=='outside'


def test_anisotropic_viewbox():
    source=f'<svg xmlns="http://www.w3.org/2000/svg" width="24mm" height="4.5mm" viewBox="0 0 12 9" preserveAspectRatio="none"><path d="{BASE}"/></svg>'
    d=z.import_svg(source); unverified(d)
    x0,y0,x1,y1=map(float,oracle(('2','0','0','.5','0','0')))
    assert z.assess_containment(d,box(x0-1e-7,y0-1e-7,x1+1e-7,y1+1e-7))=='valid'
    assert z.assess_containment(d,box(x0-1e-7,y0-1e-7,x1-1e-7,y1+1e-7))=='outside'
