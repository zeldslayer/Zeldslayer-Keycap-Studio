"""Contratos públicos: tangencia no diádica y refinamiento de anillos."""
from fractions import Fraction as F
from shapely.geometry import box, Point
import pytest
import zks_geometry as zks


def svg(body, w=12, h=6):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}">{body}</svg>'


def test_quadratic_tangent_at_non_dyadic_parameter():
    # y(t) = 4+6t-9t². Maximum exactly 5 at t=1/3 (not a subdivision vertex).
    d=zks.import_svg(svg('<path d="M1 4 Q3 7 5 1 L5 0 L1 0 Z"/>'))
    assert d.boundary_certificate.topology_status=='certified'
    assert zks.assess_containment(d,box(0,0,6,5))=='valid'
    assert zks.assess_containment(d,box(0,0,6,4.999999999))=='outside'


def test_shear_with_overlapping_axis_aligned_boxes_certifies_disjoint_hulls():
    # Physical x=2*x+0.1*y+0.1; y=0.1*x+0.2*y+0.3.
    d=zks.import_svg(svg('<path transform="matrix(2 0.1 0.1 0.2 0.1 0.3)" d="M1 1 Q3 5 5 1 L5 0 L1 0 Z"/>'))
    assert d.topology_status=='certified'
    assert d.analysis_error.total_bound_mm<=F(1,1000)
    assert zks.assess_containment(d,box(0,0,12,6))=='valid'
    # Independent analytic samples after shear.
    for i in range(101):
        t=i/100; x=1+4*t; y=1+8*t*(1-t)
        p=Point(2*x+0.1*y+0.1,0.1*x+0.2*y+0.3)
        assert d.geometry.boundary.distance(p)<=float(d.analysis_error.total_bound_mm)+1e-13


def test_cubic_tangent_and_submicron_overflow_at_non_dyadic_parameter():
    # y(t)=7-0.3*(3t-1)^2*(1+t), max 7 at t=1/3.
    d=zks.import_svg(svg('<path d="M1 6.7 C2 7.2 3 7.4 4 4.6 L4 1 L1 1 Z"/>', h=9))
    assert d.boundary_certificate.topology_status=='certified'
    assert zks.assess_containment(d,box(0,0,6,7))=='valid'
    assert zks.assess_containment(d,box(0,0,6,6.999999999))=='outside'


# Caracterización posterior: no se cuenta como RED/GREEN.
def test_irrational_cubic_extremum_compared_without_rounding_permission():
    # y=1+3t-3t³; max=1+2/sqrt(3), at t=1/sqrt(3).
    d=zks.import_svg(svg('<path d="M1 1 C2 2 3 3 4 1 L4 0 L1 0 Z"/>'))
    lo,hi=2.154700538379251,2.154700538379252
    assert (F(lo)-1)**2 < F(4,3) < (F(hi)-1)**2
    assert zks.assess_containment(d,box(0,0,6,lo))=='outside'
    assert zks.assess_containment(d,box(0,0,6,hi))=='valid'


def test_refined_anisotropic_hole_and_export_preserve_master():
    source=svg('<path fill-rule="evenodd" transform="scale(2 0.1)" d="M1 1 Q3 5 5 1 L5 5 L1 5 Z M2 3.5 L4 3.5 L4 4.5 L2 4.5 Z"/>')
    d=zks.import_svg(source)
    assert d.topology_status=='certified'
    assert len(d.geometry.interiors)==1
    assert not d.geometry.covers(Point(6,0.4))
    assert d.analysis_error.total_bound_mm==d.boundary_certificate.bound_mm+d.analysis_error.rounding_bound_mm
    assert any(x.startswith('REFINED_BOUNDARY_MATCH:') for x in d.diagnostics)
    out=zks.export_svg(d,d.canvas_mm,box(0,0,12,6))
    assert out.status=='experimental'
    assert zks.import_svg(out.svg).geometry.equals(d.geometry)
    assert zks.export_master_svg(d).svg==source
    with pytest.raises(zks.GeometryError):
        zks.export_svg(d,d.canvas_mm,box(0,0,12,6),production=True)


def test_refined_reflection_and_exact_tangency():
    d=zks.import_svg(svg('<path transform="scale(-2 0.1) translate(-6 0)" d="M1 1 Q3 5 5 1 L5 0 L1 0 Z"/>'))
    assert d.topology_status=='certified'
    assert d.analysis_error.total_bound_mm<=F(1,1000)
    # Tangency of master at exactly 3/10, compare actual binary64 limits.
    assert F(0.3)<F(3,10)<F(0.30000000000000004)
    assert zks.assess_containment(d,box(0,0,12,0.3))=='outside'
    assert zks.assess_containment(d,box(0,0,12,0.30000000000000004))=='valid'


def test_refinement_does_not_certify_a_crossing_hole():
    d=zks.import_svg(svg('<path fill-rule="evenodd" transform="scale(2 0.1)" d="M1 1 Q3 5 5 1 L5 5 L1 5 Z M2 2 L4 2 L4 4 L2 4 Z"/>'))
    assert d.boundary_certificate.topology_status=='unverified'
    assert d.analysis_error.total_bound_mm is None
    assert d.topology_status=='unverified'
