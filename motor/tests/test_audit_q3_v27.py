"""Public seam characterizations; independent ellipse support literals."""
import pytest
from shapely.geometry import box
import zks_geometry as zks

BASE = 'M4.4875 2 A2.8721 1.3055 30 0 1 7.5125 2 A2.8721 1.3055 30 1 1 6 4.1175 A2.8721 1.3055 30 0 1 4.4875 2 Z'

def drawing(path):
    return zks.import_svg(f'<svg xmlns="http://www.w3.org/2000/svg" width="12mm" height="9mm" viewBox="0 0 12 9"><path d="{path}"/></svg>')

@pytest.mark.parametrize('path', [BASE, 'M4.4875 2 a2.8721 1.3055 -330 0 1 3.025 0 a1.3055 2.8721 -240 1 1 -1.5125 2.1175 a2.8721 1.3055 390 0 1 -1.5125 -2.1175 Z'])
def test_exact_equivalent_signed_angles_and_relative_cancellation(path):
    d = drawing(path)
    assert zks.assess_containment(d, box(0,0,12,9)) == 'valid'
    assert zks.assess_containment(d, box(0,0,7,9)) == 'outside'
    assert d.topology_status == 'unverified'
    assert d.analysis_error.total_bound_mm is None

@pytest.mark.parametrize('path', [BASE.replace('30 1 1 6', '150 1 1 6'), BASE.replace('1.3055 30 1', '1.3055000001 30 1'), BASE.replace('6 4.1175','6 4.1175000001')])
def test_exact_inequality_not_erased_by_near_cancellation(path):
    d = drawing(path)
    assert zks.assess_containment(d, box(0,0,12,9)) == 'uncertain'
    assert d.topology_status == 'unverified'
    assert d.analysis_error.total_bound_mm is None

@pytest.mark.parametrize('region,expected', [
    ((4.4760075,1.4070999,9.6190812,5.0625001),'valid'),
    ((4.4760076,1,10,6),'outside'),
    ((4,1,9.6190810,6),'outside'),
    ((4,1.4071001,10,6),'outside'),
    ((4,1,10,5.0624999),'outside'),
])
def test_algebraic_center_support_against_independent_bounds(region,expected):
    d = drawing(BASE)
    assert zks.assess_containment(d, box(*region)) == expected
    assert d.topology_status == 'unverified'
    assert d.analysis_error.total_bound_mm is None
