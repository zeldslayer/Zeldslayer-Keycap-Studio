"""Contratos públicos de import_svg y Geometry Guard, sin inspeccionar internals."""
from fractions import Fraction
from shapely.geometry import box, Polygon
import zks_geometry as zks


def svg(body, width='6', height='6', view='0 0 6 6', extra=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}mm" height="{height}mm" viewBox="{view}" {extra}>{body}</svg>'


def test_quadratic_certificate_has_exact_physical_leaf_bounds():
    d = zks.import_svg(svg('<path d="M1 1 Q3 5 5 1 L5 0 L1 0 Z"/>'))
    cert = d.boundary_certificate
    assert cert is not None
    assert cert.bound_mm <= Fraction(1, 4000)
    # Independent analytic apex at t=1/2: (3,3).
    assert any(s.end_mm == (3, 3) for s in cert.segments)
    assert all(isinstance(s.error_mm, Fraction) for s in cert.segments)
    assert cert.segments[0].start_mm == (1, 1)
    assert cert.segments[-1].end_mm == (1, 1)
    assert d.analysis_error.total_bound_mm == cert.bound_mm


def test_cubic_certificate_has_analytic_apex():
    d = zks.import_svg(svg('<path d="M1 1 C1 5 5 5 5 1 L5 0 L1 0 Z"/>'))
    assert d.boundary_certificate.bound_mm <= Fraction(1,4000)
    assert any(s.end_mm == (3,4) for s in d.boundary_certificate.segments)


def test_nested_rational_transforms_and_shifted_anisotropic_viewbox():
    d = zks.import_svg(svg('<g transform="translate(2 1)"><path transform="matrix(1 0 1 1 0 0)" d="M1 1 Q3 5 5 1 L5 0 L1 0 Z"/></g>', width='12', height='3', view='1 1 6 6', extra='preserveAspectRatio="none"'))
    cert = d.boundary_certificate
    assert cert.segments[0].start_mm == (6,Fraction(1,2))
    # At t=.5, (3,3) -> (6,3) -> (8,4) -> (14,1.5).
    assert any(s.end_mm == (14,Fraction(3,2)) for s in cert.segments)
    assert cert.bound_mm <= Fraction(1,4000)


def test_guard_proves_containment_without_approving_placement_or_production():
    import pytest
    d = zks.import_svg(svg('<path d="M1.1 1 Q3.1 5 5.1 1 L5.1 0 L1.1 0 Z"/>'))
    safe = box(0,0,6,3)
    assert zks.assess_containment(d,safe)=='valid'
    assert zks.contained(d,safe)
    assert d.topology_status=='certified'
    assert zks.reposition_rectangle(d,safe).status=='uncertain'
    with pytest.raises(zks.GeometryError): zks.export_svg(d,d.canvas_mm,safe,production=True)


def test_guard_proves_overflow_by_filled_witness_not_polygon_bounds():
    d = zks.import_svg(svg('<path d="M1 1 Q3 5 5 1 L5 0 L1 0 Z"/>'))
    assert zks.assess_containment(d,box(0,0,6,2.9))=='outside'
    assert not zks.contained(d,box(0,0,6,2.9))
    # Near the analytic apex a tiny overflow cannot be dismissed as valid.
    assert zks.assess_containment(d,box(0,0,6,2.999999))!='valid'


def test_compound_path_has_separate_exact_rings():
    d = zks.import_svg(svg('<path fill-rule="evenodd" d="M1 1 Q3 5 5 1 L5 5 L1 5 Z M2 3.5 L4 3.5 L4 4.5 L2 4.5 Z"/>'))
    assert len(d.boundary_certificate.rings)==2
    assert len(d.geometry.interiors)==1
    assert zks.assess_containment(d,box(0,0,6,6))=='valid'


def test_reference_topology_proves_separated_rings_and_refuses_intersection():
    a = zks.import_svg(svg('<path fill-rule="evenodd" d="M1 1 Q3 5 5 1 L5 5 L1 5 Z M2 3.5 L4 3.5 L4 4.5 L2 4.5 Z"/>'))
    assert a.boundary_certificate.topology_status=='certified'
    b = zks.import_svg(svg('<path fill-rule="evenodd" d="M1 1 Q3 5 5 1 L5 5 L1 5 Z M2 2 L4 2 L4 4 L2 4 Z"/>'))
    assert b.boundary_certificate.topology_status=='unverified'
    assert b.analysis_error.total_bound_mm is None


def test_total_bound_accounts_for_exact_or_rounded_reference_match():
    d = zks.import_svg(svg('<path fill-rule="evenodd" d="M1 1 Q3 5 5 1 L5 5 L1 5 Z M2 3.5 L4 3.5 L4 4.5 L2 4.5 Z"/>'))
    assert d.topology_status=='certified'
    assert d.analysis_error.total_bound_mm==d.boundary_certificate.bound_mm
    assert d.analysis_error.total_bound_mm <= Fraction(1,1000)
    assert len(d.geometry.interiors)==1
    # Decimal not exactly representable by binary64: reference still valid,
    # and v0.4 adds a separately demonstrated displacement bound.
    other = zks.import_svg(svg('<path d="M1.1 1 Q3.1 5 5.1 1 L5.1 0 L1.1 0 Z"/>'))
    assert other.boundary_certificate.topology_status=='certified'
    assert other.topology_status=='certified'
    assert other.analysis_error.total_bound_mm > other.boundary_certificate.bound_mm
    assert other.analysis_error.total_bound_mm <= Fraction(1,1000)


def test_certified_experimental_export_uses_exact_decimal_coordinates():
    import re
    import pytest
    source=svg('<path d="M1.00000095367431640625 1 Q3.00000095367431640625 5 5.00000095367431640625 1 L5.00000095367431640625 0 L1.00000095367431640625 0 Z"/>')
    d=zks.import_svg(source)
    assert d.topology_status=='certified'
    out=zks.export_svg(d,d.canvas_mm,box(0,0,6,6))
    assert out.status=='experimental'
    assert '1.00000095367431640625' in out.svg
    assert zks.import_svg(out.svg).geometry.equals(d.geometry)
    assert any(x.startswith('CERTIFIED_ANALYSIS_EXPORT') for x in out.diagnostics)
    assert zks.export_master_svg(d).svg==source
    with pytest.raises(zks.GeometryError): zks.export_svg(d,d.canvas_mm,box(0,0,6,6),production=True)
    with pytest.raises(zks.GeometryError): zks.export_svg(d,d.canvas_mm,box(0,0,6,2.9))


def test_ellipse_support_function_proves_tangency_and_tiny_overflow():
    d=zks.import_svg(svg('<ellipse cx="0" cy="0" rx="3" ry="4" transform="matrix(1 0 1 1 5 5)"/>',width='12',height='12',view='0 0 12 12'))
    # x = 5+3cos(t)+4sin(t); x extrema exactly 0 and 10.
    assert zks.assess_containment(d,box(0,1,10,9))=='valid'
    assert zks.assess_containment(d,box(0.000001,1,10,9))=='outside'
    assert d.analysis_error.total_bound_mm is None
    assert d.topology_status=='unverified'


def test_guard_convex_irregular_region_uses_exact_halfplanes():
    d=zks.import_svg(svg('<path d="M1 1 Q3 5 5 1 L5 0 L1 0 Z"/>'))
    assert zks.assess_containment(d,Polygon([(0,-1),(6,-1),(6,4),(0,5)]))=='valid'
    assert zks.assess_containment(d,Polygon([(0,-1),(6,-1),(6,1),(0,5)]))=='outside'
    hole=Polygon([(0,-1),(6,-1),(6,6),(0,6)],holes=[[(2,1),(4,1),(4,2),(2,2)]])
    assert zks.assess_containment(d,hole)=='outside'  # v0.4: hueco separado dentro del relleno


def test_exact_straight_stroke_expansion_before_affine_transform():
    source=svg('<path fill="none" stroke="black" stroke-width="0.5" stroke-linecap="square" transform="scale(2 1)" d="M1 3 L2 3"/>')
    d=zks.import_svg(source)
    assert d.bounds_mm==(1.5,2.75,4.5,3.25)
    assert d.area_mm2==1.5
    assert d.topology_status=='certified'
    assert d.analysis_error.total_bound_mm==0
    assert zks.assess_containment(d,box(1.5,2.75,4.5,3.25))=='valid'
    assert zks.assess_containment(d,box(1.51,2.75,4.5,3.25))=='outside'


# Caracterización posterior a los ciclos RED/GREEN; no se contabiliza como RED.
def test_nonzero_effective_boundary_ignores_redundant_inner_ring():
    d=zks.import_svg(svg('<path fill-rule="nonzero" d="M1 1 Q3 5 5 1 L5 5 L1 5 Z M2 3.5 L4 3.5 L4 4.5 L2 4.5 Z"/>'))
    assert d.topology_status=='certified'
    assert len(d.geometry.interiors)==0
    assert d.analysis_error.total_bound_mm is not None


def test_touching_rings_never_claim_exact_topology():
    d=zks.import_svg(svg('<path fill-rule="evenodd" d="M1 1 Q3 5 5 1 L5 5 L1 5 Z M2 4 L4 4 L4 5 L2 5 Z"/>'))
    assert d.boundary_certificate.topology_status=='unverified'
    assert d.analysis_error.total_bound_mm is None


def test_unsupported_certification_remains_conservative():
    for body in (
        '<path fill="none" stroke="black" stroke-width="0.5" stroke-linecap="round" d="M1 3 L2 3"/>',
        '<path d="M1 1 Q3 5 5 1 L5 0 L1 0 Z"/><rect x="1" y="4" width="1" height="1"/>',
    ):
        d=zks.import_svg(svg(body))
        assert d.boundary_certificate is None
        assert d.analysis_error.total_bound_mm is None
        assert zks.assess_containment(d,box(-10,-10,10,10))=='uncertain'


def test_exact_certificate_does_not_expand_safe_region_by_tolerance():
    d=zks.import_svg(svg('<circle cx="3" cy="3" r="2"/>'))
    assert zks.assess_containment(d,box(1,1,5,5))=='valid'
    assert zks.assess_containment(d,box(1.000000000000001,1,5,5))=='outside'
    assert zks.assess_containment(d,Polygon([(0,0),(6,0),(6,6),(3,3),(0,6)]))=='uncertain'


def test_error_bound_against_independent_quadratic_samples():
    from shapely.geometry import Point
    d=zks.import_svg(svg('<path d="M1 1 Q3 5 5 1 L5 0 L1 0 Z"/>'))
    errors=[]
    for i in range(1,258):
        t=i/259
        p=Point(1+4*t,1+8*t*(1-t))
        errors.append(d.geometry.boundary.distance(p))
    assert 0<max(errors)<=float(d.analysis_error.total_bound_mm)


def test_butt_stroke_with_non_dyadic_width_certifies_rounding():
    d=zks.import_svg(svg('<path fill="none" stroke="black" stroke-width="0.4" d="M1 3 L2 3"/>'))
    assert d.boundary_certificate is not None
    assert 0 < d.analysis_error.total_bound_mm < Fraction(1,1000)
    assert zks.assess_containment(d,box(0,0,6,6))=='valid'
