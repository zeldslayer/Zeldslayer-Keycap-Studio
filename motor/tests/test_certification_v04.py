"""Contratos de importación y Guard: decimal y cota acumulada."""
from fractions import Fraction as F
from shapely.geometry import box, Polygon, Point
import zks_geometry as zks


def svg(body, width='6', height='6', view='0 0 6 6', extra=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}mm" height="{height}mm" viewBox="{view}" {extra}>{body}</svg>'


def test_decimal_quadratic_certifies_actual_analysis_with_rounding_budget():
    source=svg('<path d="M1.1 1 Q3.1 5 5.1 1 L5.1 0 L1.1 0 Z"/>')
    d=zks.import_svg(source)
    assert d.topology_status=='certified'
    assert d.analysis_error.total_bound_mm > d.boundary_certificate.bound_mm
    assert d.analysis_error.total_bound_mm <= F(1,1000)
    assert zks.export_master_svg(d).svg==source


def test_decimal_hole_and_accumulated_error_survive_experimental_export():
    source=svg('<path fill-rule="evenodd" d="M1.1 1 Q3.1 5 5.1 1 L5.1 5 L1.1 5 Z M2.1 3.5 L4.1 3.5 L4.1 4.5 L2.1 4.5 Z"/>')
    d=zks.import_svg(source)
    assert d.topology_status=='certified'
    assert len(d.geometry.interiors)==1
    assert not d.geometry.covers(Point(3,4))
    assert F(0)<d.analysis_error.rounding_bound_mm<F(1,10**12)
    assert d.analysis_error.total_bound_mm==d.boundary_certificate.bound_mm+d.analysis_error.rounding_bound_mm
    out=zks.export_svg(d,d.canvas_mm,box(0,0,6,6))
    assert out.status=='experimental'
    assert zks.import_svg(out.svg).geometry.equals(d.geometry)
    assert zks.export_master_svg(d).svg==source


def test_quadrant_rotation_about_decimal_center_has_rational_certificate():
    d=zks.import_svg(svg('<path transform="rotate(90 3.1 3.2)" d="M1.1 1.2 Q3.1 5.2 5.1 1.2 L5.1 0.2 L1.1 0.2 Z"/>',width='8',height='8',view='0 0 8 8'))
    assert d.boundary_certificate is not None
    assert d.boundary_certificate.segments[0].start_mm==(F(51,10),F(12,10))
    assert d.topology_status=='certified'
    assert d.analysis_error.total_bound_mm<=F(1,1000)
    assert zks.assess_containment(d,box(0,0,7,6))=='valid'


def test_concave_safe_region_proves_containment_without_using_its_bbox():
    d=zks.import_svg(svg('<path d="M1.1 1 Q2.1 3 3.1 1 L3.1 0.5 L1.1 0.5 Z"/>'))
    safe=Polygon([(0,0),(6,0),(6,6),(4,6),(4,3),(0,3)])
    assert zks.assess_containment(d,safe)=='valid'
    # A notch intersects the real fill, even though the bbox contains it.
    notch=Polygon([(0,0),(6,0),(6,6),(2.5,6),(2.5,1),(2,1),(2,6),(0,6)])
    assert zks.assess_containment(d,notch)!='valid'


def test_region_hole_inside_master_fill_proves_overflow_without_crossing_boundaries():
    d=zks.import_svg(svg('<path d="M1 1 Q3 5 5 1 L5 5 L1 5 Z"/>'))
    safe=Polygon([(0,0),(6,0),(6,6),(0,6)],holes=[[(2,4),(4,4),(4,4.5),(2,4.5)]])
    assert zks.assess_containment(d,safe)=='outside'
    safe2=Polygon([(0,0),(6,0),(6,6),(0,6)],holes=[[(0.25,0.25),(0.5,0.25),(0.5,0.5),(0.25,0.5)]])
    assert zks.assess_containment(d,safe2)=='valid'


def test_relative_smooth_path_has_certificate_equivalent_to_explicit_path():
    relative=svg('<path d="m1.1 1 q1 2 2 0 t2 0 l0 3 h-4 z"/>')
    absolute=svg('<path d="M1.1 1 Q2.1 3 3.1 1 Q4.1 -1 5.1 1 L5.1 4 L1.1 4 Z"/>')
    a,b=map(zks.import_svg,(relative,absolute))
    assert a.boundary_certificate is not None
    assert a.boundary_certificate==b.boundary_certificate
    assert a.topology_status==b.topology_status=='certified'
    assert a.analysis_error.total_bound_mm<=F(1,1000)


def test_cubic_decimal_with_different_l1_subdivision_can_certify_euclidean_bound():
    source=svg('<path d="M1.1 1 c0 4 4 4 4 0 l0 -0.5 h-4 z"/>')
    d=zks.import_svg(source)
    assert d.topology_status=='certified'
    assert d.analysis_error.total_bound_mm<=F(1,1000)
    assert any(s.end_mm==(F(31,10),F(4)) for s in d.boundary_certificate.segments)
    # Independent cubic parameterization, not a reproduction of subdivision.
    for i in range(1,98):
        t=i/98
        x=1.1+4*(3*t*t-2*t*t*t)
        y=1+12*t*(1-t)
        assert d.geometry.boundary.distance(Point(x,y))<=float(d.analysis_error.total_bound_mm)+1e-14


# Caracterizaciones posteriores, no se contabilizan como ciclos RED/GREEN.
def test_decimal_nested_transforms_include_actual_displacement():
    d=zks.import_svg(svg('<g transform="translate(0.15 0.3)"><path transform="scale(0.5 0.5)" d="M1.1 1 Q3.1 5 5.1 1 L5.1 0 L1.1 0 Z"/></g>'))
    assert d.boundary_certificate.segments[0].start_mm==(F(7,10),F(4,5))
    assert d.topology_status=='certified'
    assert F(0)<d.analysis_error.rounding_bound_mm<F(1,10**12)
    assert d.analysis_error.total_bound_mm<=F(1,1000)


def test_unequal_subdivisions_certify_anisotropic_analysis():
    d=zks.import_svg(svg('<path transform="scale(2 0.1)" d="M1 1 Q3 5 5 1 L5 0 L1 0 Z"/>'))
    assert d.boundary_certificate is not None
    assert d.topology_status=="certified"
    assert len(d.boundary_certificate.segments)!=len(d.geometry.exterior.coords)-1
    assert F(0)<d.analysis_error.rounding_bound_mm<=F(1,4000)
    assert d.analysis_error.total_bound_mm<=F(1,1000)
    assert zks.assess_containment(d,box(0,0,12,6))=='valid'


def test_implicit_move_repetition_and_cubic_reflection():
    a=zks.import_svg(svg('<path d="M0.5 2 c0.5 -1 1.5 -1 2 0 s1.5 1 2 0 v3 h-4 z"/>'))
    b=zks.import_svg(svg('<path d="M0.5 2 C1 1 2 1 2.5 2 C3 3 4 3 4.5 2 L4.5 5 0.5 5 Z"/>'))
    assert a.boundary_certificate==b.boundary_certificate
    assert a.topology_status==b.topology_status=='certified'
    c=zks.import_svg(svg('<path d="M0.5 5 0.5 2 C1 1 2 1 2.5 2 C3 3 4 3 4.5 2 L4.5 5 Z"/>'))
    assert c.topology_status=='certified'
    assert c.geometry.equals(b.geometry)


def test_region_hole_in_master_hole_and_contact_are_distinguished():
    d=zks.import_svg(svg('<path fill-rule="evenodd" d="M1 1 Q3 5 5 1 L5 5 L1 5 Z M2 3.5 L4 3.5 L4 4.5 L2 4.5 Z"/>'))
    outer=[(0,0),(6,0),(6,6),(0,6)]
    hole=Polygon(outer,holes=[[(2.5,3.75),(3.5,3.75),(3.5,4.25),(2.5,4.25)]])
    assert zks.assess_containment(d,hole)=='valid'
    contact=Polygon(outer,holes=[[(2.5,3.5),(3.5,3.5),(3.5,4.25),(2.5,4.25)]])
    assert zks.assess_containment(d,contact)=='uncertain'
