"""Public seams from PLAN-TDD-v0.6; independent algebraic fixtures."""
from fractions import Fraction as F
from shapely.geometry import box, Polygon, Point
import pytest
import zks_geometry as zks


def svg(body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="12mm" height="9mm" viewBox="0 0 12 9">{body}</svg>'


def test_rotated_square_contained_with_algebraic_margin():
    # Minimum x = sqrt(3)/2 - 1, at the vertex (1,2).
    assert (F(-.14)+1)**2 < F(3,4)
    d=zks.import_svg(svg('<path transform="rotate(30)" d="M1 1 L2 1 L2 2 L1 2 Z"/>'))
    assert d.boundary_certificate is not None
    assert d.topology_status != 'polygonal'
    assert zks.assess_containment(d,box(-.14,0,2,3))=='valid'


def test_rotated_effective_vertex_proves_submicron_overflow():
    # Actual min x = sqrt(3)/2 - 1 < supplied binary64 limit by <1e-6.
    limit=-.1339745
    assert (F(limit)+1)**2 > F(3,4)
    d=zks.import_svg(svg('<path transform="rotate(30)" d="M1 1 L2 1 L2 2 L1 2 Z"/>'))
    assert zks.assess_containment(d,box(limit,0,2,3))=='outside'


def test_nested_affine_rotation_preserves_hole_and_propagates_total_bound():
    from decimal import Decimal as D, localcontext
    source=svg('<g transform="matrix(2 0.1 0.1 0.2 0.1 0.3)"><path fill-rule="evenodd" transform="rotate(30 3.1 3.2)" d="M1 1 Q3 5 5 1 L5 5 L1 5 Z M2 3.5 L4 3.5 L4 4.5 L2 4.5 Z"/></g>')
    d=zks.import_svg(source)
    assert d.topology_status=='certified'
    assert len(d.geometry.interiors)==1
    cert=d.boundary_certificate
    assert 0 < cert.transform_bound_mm < F(1,10**25)
    assert d.analysis_error.total_bound_mm == cert.bound_mm+cert.transform_bound_mm+d.analysis_error.rounding_bound_mm
    assert d.analysis_error.total_bound_mm <= F(1,1000)
    # Independent algebraic point on the original quadratic and center of hole.
    with localcontext() as ctx:
        ctx.prec=65
        c=D(3).sqrt()/2
        def ideal(x,y):
            x,y=D(x)-D('3.1'),D(y)-D('3.2')
            X,Y=c*x-y/2+D('3.1'),x/2+c*y+D('3.2')
            return Point(float(2*X+D('.1')*Y+D('.1')),float(D('.1')*X+D('.2')*Y+D('.3')))
        assert not d.geometry.covers(ideal(3,4))
        for i in range(51):
            t=D(i)/50
            assert d.geometry.boundary.distance(ideal(1+4*t,1+8*t*(1-t))) <= float(d.analysis_error.total_bound_mm)+1e-13
    assert zks.export_master_svg(d).svg==source
    with pytest.raises(zks.GeometryError):
        zks.export_svg(d,d.canvas_mm,box(-5,-5,15,15),production=True)


def test_previous_unsupported_rotation_15_degrees_is_now_certified():
    # Same historical fixture and canvas as v0.3 negative characterization.
    source='<svg xmlns="http://www.w3.org/2000/svg" width="6mm" height="6mm" viewBox="0 0 6 6" ><path transform="rotate(15 3 3)" d="M1 1 Q3 5 5 1 L5 0 L1 0 Z"/></svg>'
    d=zks.import_svg(source)
    assert d.topology_status=='certified'
    assert d.boundary_certificate.topology_status=='certified'
    assert 0 < d.boundary_certificate.transform_bound_mm < d.analysis_error.total_bound_mm <= F(1,1000)
    assert zks.assess_containment(d,box(-10,-10,10,10))=='valid'


@pytest.mark.parametrize('angle', ['-330','390','30.0'])
def test_equivalent_degrees_reduce_exactly(angle):
    d=zks.import_svg(svg(f'<path transform="rotate({angle})" d="M1 1 L2 1 L2 2 L1 2 Z"/>'))
    assert d.topology_status=='certified'
    assert zks.assess_containment(d,box(-.14,0,2,3))=='valid'
    assert zks.assess_containment(d,box(-.1339745,0,2,3))=='outside'
    # Nominal reference independent of angle representative.
    base=zks.import_svg(svg('<path transform="rotate(30)" d="M1 1 L2 1 L2 2 L1 2 Z"/>'))
    assert d.boundary_certificate==base.boundary_certificate


def test_exact_tangency_not_decided_by_approximate_trig():
    d=zks.import_svg(svg('<path transform="rotate(30)" d="M0 1 L1 1 L0 2 Z"/>'))
    # x = -1 at (0,2), but this implementation does not exploit sin30=1/2.
    assert d.topology_status=='certified'
    assert zks.assess_containment(d,box(-1,0,2,3))=='uncertain'
    assert zks.assess_containment(d,box(-1.000000000000001,0,2,3))=='valid'
    assert zks.assess_containment(d,box(-.999999999999999,0,2,3))=='outside'


def test_near_quadrant_decimal_is_not_rounded_to_exact_quadrant():
    d=zks.import_svg(svg('<path transform="rotate(90.000000000000000000000000001)" d="M1 1 L2 1 L2 2 L1 2 Z"/>'))
    # cos < 0 and sin close to 1: x of (2,2) is strictly below -2.
    assert d.boundary_certificate.transform_bound_mm>0
    assert zks.assess_containment(d,box(-2,0,0,3))=='outside'


def test_crossing_hole_is_not_certified_by_affine_invertibility_alone():
    d=zks.import_svg(svg('<path fill-rule="evenodd" transform="rotate(30)" d="M1 1 Q3 5 5 1 L5 5 L1 5 Z M2 2 L4 2 L4 4 L2 4 Z"/>'))
    assert d.boundary_certificate.topology_status=='unverified'
    assert d.topology_status=='unverified'
    assert d.analysis_error.total_bound_mm is None
    # A generous convex control enclosure can prove containment separately.
    assert zks.assess_containment(d,box(-10,-10,15,15))=='valid'
    assert zks.assess_containment(d,box(-1,0,2,3))=='uncertain'


def test_interval_reference_does_not_generalize_to_nonconvex_region():
    d=zks.import_svg(svg('<path transform="rotate(30)" d="M1 1 L2 1 L2 2 L1 2 Z"/>'))
    region=Polygon([(-4,-4),(6,-4),(6,6),(4,4),(-4,6)])
    assert zks.assess_containment(d,region)=='uncertain'


@pytest.mark.parametrize('body', [
    '<rect transform="rotate(30)" x="1" y="1" width="1" height="1"/>',
    '<circle transform="rotate(30)" cx="3" cy="3" r="1"/>',
    '<path transform="rotate(30)" d="M1 1 L2 1 L2 2 Z"/><rect x="4" y="4" width="1" height="1"/>',
    '<path transform="rotate(30, 1, 1)" d="M1 1 L2 1 L2 2 Z"/>',
    '<path transform="rotate(1e-25)" d="M1 1 L2 1 L2 2 Z"/>',
    '<path transform="rotate(30)" fill="none" stroke="black" d="M1 1 L2 2"/>',
])
def test_unsupported_interval_routes_do_not_fall_back_to_polygonal(body):
    d=zks.import_svg(svg(body))
    assert d.boundary_certificate is None
    assert d.topology_status=='unverified'
    assert d.analysis_error.total_bound_mm is None
    assert zks.assess_containment(d,box(-10,-10,15,15))=='uncertain'


@pytest.mark.parametrize('angle,sign_s,sign_c', [(30,1,1),(150,1,-1),(210,-1,-1),(330,-1,1)])
def test_algebraic_coordinate_enclosed_in_every_quadrant(angle,sign_s,sign_c):
    d=zks.import_svg(svg(f'<path transform="rotate({angle})" d="M1 1 L2 1 L2 2 L1 2 Z"/>'))
    cert=d.boundary_certificate
    assert d.topology_status=='certified'
    x,y=cert.rings[0][0].start_mm  # affine image of exact (1,1)
    e=cert.transform_bound_mm
    # x = sign_c*sqrt(3)/2 - sign_s/2; y = sign_c*sqrt(3)/2 + sign_s/2.
    for p in (sign_c*(x+F(sign_s,2)),sign_c*(y-F(sign_s,2))):
        assert 0 < p-e and (p-e)**2 <= F(3,4) <= (p+e)**2


def test_composition_of_two_nonquadrantal_rotations_encloses_exact_quadrant():
    d=zks.import_svg(svg('<g transform="translate(6 1) rotate(30)"><path transform="rotate(60)" d="M1 1 L2 1 L2 2 L1 2 Z"/></g>'))
    cert=d.boundary_certificate
    x,y=cert.rings[0][0].start_mm
    assert abs(x-5)+abs(y-2)<=cert.transform_bound_mm
    assert d.topology_status=='certified'
    safe=box(3,1,6,4)
    assert zks.assess_containment(d,safe)=='valid'
    out=zks.export_svg(d,d.canvas_mm,safe)
    assert out.status=='experimental'
    assert zks.import_svg(out.svg).geometry.equals(d.geometry)
    assert zks.export_master_svg(d).svg==d.original_svg


def test_interval_operation_budget_fails_closed_for_nested_groups():
    # Each group is accepted by the numerical importer; >64 transforms
    # in total exceed the independent interval proof's budget.
    group='<g transform="'+' '.join(['rotate(30)']*13)+'">'
    d=zks.import_svg(svg(group*5+'<path d="M1 1 L2 1 L2 2 L1 2 Z"/>'+'</g>'*5))
    assert d.boundary_certificate is None
    assert d.topology_status=='unverified'
    assert zks.assess_containment(d,box(-10,-10,15,15))=='uncertain'
