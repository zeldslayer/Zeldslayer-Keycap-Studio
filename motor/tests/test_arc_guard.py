"""Public import/Guard seam; arc caps are not complete ellipses."""
from shapely.geometry import box
import zks_geometry as zks


def drawing(path, transform=''):
    return zks.import_svg(f'<svg xmlns="http://www.w3.org/2000/svg" width="12mm" height="9mm" viewBox="0 0 12 9"><path {transform} d="{path}"/></svg>')


def test_semicircle_cap_containment_does_not_include_other_half():
    d = drawing('M1 3 A2 1 0 0 1 5 3 Z')
    # Upper half of ellipse centered (3,3), radii (2,1).
    assert zks.assess_containment(d, box(1,2,5,3)) == 'valid'
    assert zks.assess_containment(d, box(1,2.0000001,5,3)) == 'outside'
    # Proof of the master fill is separate from GEOS correspondence.
    assert d.topology_status == 'unverified'
    assert d.analysis_error.total_bound_mm is None


def test_svg_radius_correction_preserves_selected_half():
    # Both radii must double; sweep=0 selects the lower half.
    d = drawing('M1 3 A1 .5 0 1 0 5 3 Z')
    assert zks.assess_containment(d, box(1,3,5,4)) == 'valid'
    assert zks.assess_containment(d, box(1,3,5,3.9999999)) == 'outside'


def test_large_arc_flag_changes_cap_not_just_direction():
    small = drawing('M1 3 A2 2 0 0 1 3 1 Z')
    large = drawing('M1 3 A2 2 0 1 1 3 1 Z')
    # Small: center (3,3), upper-left quarter arc. Large: center (1,1).
    region=box(1,1,3,3)
    assert zks.assess_containment(small,region) == 'valid'
    assert zks.assess_containment(large,region) == 'outside'
    assert zks.assess_containment(large,box(-1,-1,3,3)) == 'valid'


def test_nonquadrantal_ellipse_rotation_with_radius_correction():
    # phi=30: lambda=7/4, so y-radius after correction is exactly 7/4.
    # x-radius=sqrt(91)/4; upper cap excludes the ellipse's right extremum.
    d = drawing('M1 3 A2 1 30 0 1 5 3 Z')
    assert zks.assess_containment(d,box(.6,1.2499999,5.0001,3)) == 'valid'
    assert zks.assess_containment(d,box(.6,1.2500001,5.0001,3)) == 'outside'


def test_affine_rotation_of_cap_preserves_its_directed_chord():
    d = drawing('M1 3 A2 2 0 0 1 5 3 Z','transform="rotate(30 3 3)"')
    # Upper semicircle rotated 30 degrees around its center: maximum y=4,
    # at the right endpoint, rather than 5 as for the whole circle.
    assert zks.assess_containment(d,box(.9,.9,5.1,4.000001)) == 'valid'
    assert zks.assess_containment(d,box(.9,.9,5.1,3.999999)) == 'outside'


def test_guard_fails_closed_when_safe_region_exceeds_interval_budget():
    d = drawing('M1 3 A2 1 0 0 1 5 3 Z')
    # Finite valid polygon, but intermediate products exceed 10**60.
    assert zks.assess_containment(d,box(-1e40,-1e40,1e40,1e40)) == 'uncertain'


def test_relative_arc_and_comma_separators_keep_endpoint_semantics():
    d = drawing('m1,3 a1,.5 0 0 0 4,0 z')
    assert zks.assess_containment(d,box(1,3,5,4)) == 'valid'
    assert zks.assess_containment(d,box(1,3,4.9999999,4)) == 'outside'


# Characterizations after the seven test-first cycles, not additional REDs.
import pytest
from shapely.geometry import Polygon


@pytest.mark.parametrize('large,sweep,region,other', [
    (0,0, (1,1,3,3), (-1,-1,1,1)),
    (0,1, (1,1,3,3), (-1,-1,1,1)),
    (1,0, (-1,-1,5,5), (1,1,3,3)),
    (1,1, (-1,-1,5,5), (1,1,3,3)),
])
def test_all_flag_combinations(large,sweep,region,other):
    d=drawing(f'M1 3 A2 2 0 {large} {sweep} 3 1 Z')
    assert zks.assess_containment(d,box(*region))=='valid'
    assert zks.assess_containment(d,box(*other))=='outside'


def test_reflection_flips_chord_side():
    d=drawing('M1 3 A2 1 0 0 1 5 3 Z','transform="matrix(1 0 0 -1 0 6)"')
    assert zks.assess_containment(d,box(1,3,5,4))=='valid'
    assert zks.assess_containment(d,box(1,3,5,3.9999999))=='outside'


def test_nonconvex_and_hole_regions_are_not_certified_by_convex_proof():
    d=drawing('M1 3 A2 1 0 0 1 5 3 Z')
    assert zks.assess_containment(d,Polygon([(0,0),(6,0),(6,6),(3,4),(0,6)]))=='uncertain'
    assert zks.assess_containment(d,Polygon([(0,0),(6,0),(6,6),(0,6)],holes=[[(2,2),(4,2),(4,3),(2,3)]]))=='uncertain'


@pytest.mark.parametrize('path', [
    'M1 1 A0 2 0 0 1 5 1 V5 H1 Z',
    'M1 1 A2 2 0 0 1 1 1 L5 1 V5 H1 Z',
    'M1 3 A2 1 0 0 1 5 3 L5 5 L1 5 Z',
])
def test_unsupported_or_degenerate_arc_paths_remain_unverified(path):
    d=drawing(path)
    assert d.boundary_certificate is None
    assert d.analysis_error.total_bound_mm is None
    assert zks.assess_containment(d,box(-10,-10,10,10))=='uncertain'


def test_exact_tangent_at_rotated_corrected_arc_is_not_assumed():
    d=drawing('M1 3 A2 1 30 0 1 5 3 Z')
    assert zks.assess_containment(d,box(.6,1.25,5.0001,3))=='uncertain'


def test_preserves_master_and_does_not_unlock_export():
    d=drawing('M1 3 A2 1 0 0 1 5 3 Z')
    safe=box(0,0,12,9)
    assert zks.assess_containment(d,safe)=='valid'
    assert zks.export_master_svg(d).svg==d.original_svg
    assert d.topology_status=='unverified'
    assert d.analysis_error.total_bound_mm is None
    with pytest.raises(zks.GeometryError):
        zks.export_svg(d,d.canvas_mm,safe)
    with pytest.raises(zks.GeometryError):
        zks.export_svg(d,d.canvas_mm,safe,production=True,allow_uncertain=True)


def test_uncorrected_ellipse_with_irrational_center():
    # Center y=3+2*sqrt(5)/3; upper apex y=1+2*sqrt(5)/3.
    d=drawing('M1 3 A3 2 0 0 1 5 3 Z')
    assert zks.assess_containment(d,box(1,2.49,5,3))=='valid'
    assert zks.assess_containment(d,box(1,2.50,5,3))=='outside'


def test_convex_oblique_halfplane_uses_cap_not_full_ellipse():
    d=drawing('M1 3 A2 2 0 0 1 3 1 Z')
    # x+y <= 4 includes the cap and its chord, but not the full ellipse.
    assert zks.assess_containment(d,Polygon([(0,0),(4,0),(0,4)]))=='valid'
    assert zks.assess_containment(d,Polygon([(0,0),(3.9999999,0),(0,3.9999999)]))=='outside'


def test_quadrantal_internal_rotation():
    d=drawing('M3 1 A2 1 90 0 1 3 5 Z')
    assert zks.assess_containment(d,box(3,1,4,5))=='valid'
    assert zks.assess_containment(d,box(3,1,3.9999999,5))=='outside'


def test_two_complementary_arcs_certify_master_only():
    d=drawing('M1 3 A2 2 0 0 1 5 3 A2 2 0 0 1 1 3 Z')
    assert zks.assess_containment(d,box(1,1,5,5))=='valid'
    assert zks.assess_containment(d,box(1,1,5,4.9999999))=='outside'
    assert d.topology_status=='unverified'
    assert d.analysis_error.total_bound_mm is None

@pytest.mark.parametrize('path', [
    'M1 3 A2 1 0 0 1 5 3 A2 2 0 0 1 1 3 Z',
    'm1 3 a2 1 0 0 1 4 0 a2 2 0 0 1 -4 0 z',
])
def test_asymmetric_arc_pair(path):
    d=drawing(path)
    assert zks.assess_containment(d,box(1,2,5,5))=='valid'
    assert zks.assess_containment(d,box(1,2.000001,5,5))=='outside'
    assert zks.assess_containment(d,box(1,2,5,4.999999))=='outside'
    assert d.analysis_error.total_bound_mm is None


def test_four_arcs_complete_circle():
    d=drawing('M1 3 A2 2 0 0 1 3 1 A2 2 0 0 1 5 3 A2 2 0 0 1 3 5 A2 2 0 0 1 1 3 Z')
    assert zks.assess_containment(d,box(1,1,5,5))=='valid'
    assert zks.assess_containment(d,box(1,1,5,4.9999999))=='outside'
    assert d.analysis_error.total_bound_mm is None
    assert d.topology_status=='unverified'


@pytest.mark.parametrize('path,transform,region,expected',[
    ('M1 3 A2 1 0 0 1 3 2 A2 1 0 0 1 5 3 A2 1 0 0 1 3 4 A2 1 0 0 1 1 3 Z','', (1,2,5,4),'valid'),
    ('M1 3 A2 2 0 0 1 3 1 A2 2 0 0 1 5 3 A2 2 0 0 1 3 5 A2 2 0 0 1 1 3 Z','transform="rotate(30 3 3)"',(.999999, .999999,5.000001,5.000001),'valid'),
    ('M1 3 A2 2 0 0 1 3 1 A2 2 0 0 1 5 3 A2 2 0 0 1 3 5 A2 2 0 0 1 1 3 Z','transform="rotate(30 3 3)"',(1.000001,0,6,6),'outside'),
    ('M1 3 A2 2 0 0 1 3 1 A2 2 0 0 1 5 3 A2 2 0 0 0 3 5 A2 2 0 0 1 1 3 Z','',(0,0,6,6),'uncertain'),
])
def test_arc_ring_characterizations(path,transform,region,expected):
    d=drawing(path,transform)
    assert zks.assess_containment(d,box(*region))==expected
    assert d.analysis_error.total_bound_mm is None


def test_ring_equivalent_axis_parameterizations():
    d=drawing('M1 3 A2 1 0 0 1 3 2 A1 2 90 0 1 5 3 A2 1 180 0 1 3 4 A1 2 270 0 1 1 3 Z')
    assert zks.assess_containment(d,box(1,2,5,4))=='valid'
    assert zks.assess_containment(d,box(1,2,5,3.9999999))=='outside'
    assert d.topology_status=='unverified'
    assert d.analysis_error.total_bound_mm is None


def test_three_unequal_arcs_complete_circle():
    d=drawing('M11 6 A5 5 0 0 1 3 10 A5 5 0 0 1 3 2 A5 5 0 0 1 11 6 Z')
    assert zks.assess_containment(d,box(1,1,11,11))=='valid'
    assert zks.assess_containment(d,box(1,1,10.9999999,11))=='outside'
    assert d.analysis_error.total_bound_mm is None


def test_repeated_ellipse_traversal_not_certified():
    lap=' A2 2 0 0 1 3 1 A2 2 0 0 1 5 3 A2 2 0 0 1 3 5 A2 2 0 0 1 1 3'
    with pytest.raises(zks.GeometryError):
        drawing('M1 3'+lap+lap+' Z')


def test_circle_internal_rotations_do_not_change_master():
    d=drawing('M1 3 A2 2 30 0 1 3 1 A2 2 45 0 1 5 3 A2 2 60 0 1 3 5 A2 2 17 0 1 1 3 Z')
    assert zks.assess_containment(d,box(1,1,5,5))=='valid'
    assert zks.assess_containment(d,box(1,1,5,4.9999999))=='outside'
    assert d.topology_status=='unverified'
    assert d.analysis_error.total_bound_mm is None


def test_rotated_ellipse_with_irrational_axes():
    # Center (6,4), Q=[[17,8],[8,17]], coordinate extrema 6/4 +/- sqrt(17).
    d=drawing('M7 8 A5 3 45 0 1 2 3 A3 5 135 0 1 5 0 A5 3 225 0 1 10 5 A3 5 315 0 1 7 8 Z')
    assert zks.assess_containment(d,box(1.8768943,-.1231057,10.1231057,8.1231057))=='valid'
    assert zks.assess_containment(d,box(1.8768945,-1,11,9))=='outside'
    assert d.analysis_error.total_bound_mm is None


def test_nearly_equal_rotated_ellipses_not_assumed_equal():
    d=drawing('M7 8 A5 3 45 0 1 2 3 A3 5.0000001 135 0 1 5 0 A5 3 225 0 1 10 5 A3 5 315 0 1 7 8 Z')
    assert zks.assess_containment(d,box(-10,-10,20,20))=='uncertain'
    assert d.analysis_error.total_bound_mm is None


def test_quadratic_center_and_shape_complete_ellipse():
    # Rational triangle on a 30-degree ellipse. Center lies beyond one
    # chord, so that gap is traversed by a major arc. Radii are exact.
    d=drawing('M4.4875 2 A2.8721 1.3055 30 0 1 7.5125 2 A2.8721 1.3055 30 1 1 6 4.1175 A2.8721 1.3055 30 0 1 4.4875 2 Z')
    assert zks.assess_containment(d,box(0,0,12,9))=='valid'
    assert zks.assess_containment(d,box(0,0,7,9))=='outside'
    assert d.topology_status=='unverified'
    assert d.analysis_error.total_bound_mm is None


@pytest.mark.parametrize('path,expected', [
    ('M4.4875 2 A2.8721 1.3055 30 0 1 7.5125 2 A1.3055 2.8721 120 1 1 6 4.1175 A2.8721 1.3055 210 0 1 4.4875 2 Z','valid'),
    ('M2 4.4875 A2.8721 1.3055 60 0 0 2 7.5125 A2.8721 1.3055 60 1 0 4.1175 6 A2.8721 1.3055 60 0 0 2 4.4875 Z','valid'),
    ('M4.4875 2 A2.8721 1.3055 30 0 1 7.5125 2 A2.8721001 1.3055 30 1 1 6 4.1175 A2.8721 1.3055 30 0 1 4.4875 2 Z','uncertain'),
    ('M4.4875 2 A2.8721 1.3055 30 0 1 7.5125 2 A2.8721 1.3055 30 0 1 6 4.1175 A2.8721 1.3055 30 0 1 4.4875 2 Z','uncertain'),
])
def test_quadratic_ring_characterizations(path,expected):
    d=drawing(path)
    assert zks.assess_containment(d,box(-10,-10,20,20))==expected
    assert d.topology_status=='unverified'
    assert d.analysis_error.total_bound_mm is None
