import pytest
from shapely.geometry import box, Polygon
from shapely.affinity import rotate
import zks_geometry as zks

def test_safe_region_tests_final_contour_and_holes():
    safe=box(.5,.5,11.5,11.5)
    assert zks.contained(box(.5,.5,4.5,4.5),safe)
    assert not zks.contained(box(.4999,.5,4.5,4.5),safe)
    assert not zks.contained(rotate(box(.5,.5,4.5,4.5),45),safe)
    with_hole=Polygon([(0,0),(12,0),(12,12),(0,12)],holes=[[(5,5),(7,5),(7,7),(5,7)]])
    assert not zks.contained(box(4,4,8,8),with_hole)

def test_minimum_reposition_without_deformation_or_clipping():
    safe=box(.5,.5,11.5,11.5)
    original=box(8.5,4,12.5,8)
    result=zks.reposition_rectangle(original,safe)
    assert result.status=='repositioned'
    assert result.offset_mm==(-1,0)
    assert result.geometry.bounds==(7.5,4,11.5,8)
    assert result.geometry.area==original.area==16
    assert original.bounds==(8.5,4,12.5,8)
    assert zks.reposition_rectangle(box(0,0,12,12),safe).status=='no_fit'

def test_collision_between_independent_legends():
    a=box(1,1,3,3)
    assert zks.collides(a,box(2,2,4,4))
    assert zks.collides(a,box(3,1,4,3)) # contacto: política conservadora sin separación calibrada
    assert not zks.collides(a,box(3.1,1,4,3))
    p=zks.reposition_rectangle(box(8.5,4,12.5,8),box(.5,.5,11.5,11.5), obstacles=[box(7,4,8,8)])
    assert p.status=='collision_unresolved'
    assert p.offset_mm==(0,0)

def test_offsets_are_absolute_and_do_not_accumulate():
    original=box(0,0,2,2)
    offsets=zks.Offsets(anchor=(3,4), optical=(.2,-.1), manual=(.5,0), geometric=(-1,0))
    first=zks.place_from_master(original,offsets)
    second=zks.place_from_master(original,offsets)
    assert first.equals(second)
    assert first.bounds==pytest.approx((2.7,3.9,4.7,5.9))
    assert original.bounds==(0,0,2,2)

def test_manual_override_takes_precedence_over_optical_heuristic():
    master=box(0,0,2,2)
    offsets=zks.Offsets(anchor=(3,4),optical=(.2,-.1),manual=(.5,0),geometric=(-1,0))
    assert zks.place_from_master(master,offsets,manual_overrides_optical=True).bounds==pytest.approx((2.5,4,4.5,6))
