"""Public seams: cyclic order, orientation and rejection of non-simple rings."""
import pytest
from shapely.geometry import box
import zks_geometry as z

# Independent support bounds from 5a.1; triangle signed area is positive.
P = ('4.4875 2', '7.5125 2', '6 4.1175')


def drawing(path):
    return z.import_svg(f'<svg xmlns="http://www.w3.org/2000/svg" width="12mm" height="9mm" viewBox="0 0 12 9"><path d="{path}"/></svg>')


@pytest.mark.parametrize('start', range(3))
@pytest.mark.parametrize('direction', [1, -1])
def test_cyclic_start_and_reversal(start, direction):
    # Major gap is the edge joining vertices 1 and 2 in either direction.
    indices = [(start + direction*k)%3 for k in range(4)]
    path = 'M'+P[start]
    for i,j in zip(indices,indices[1:]):
        path += f' A2.8721 1.3055 30 {int({i,j}=={1,2})} {int(direction==1)} {P[j]}'
    d = drawing(path+' Z')
    assert d.topology_status == 'unverified'
    assert d.analysis_error.total_bound_mm is None
    assert z.assess_containment(d,box(4.4760075,1.4070999,9.6190812,5.0625001)) == 'valid'
    assert z.assess_containment(d,box(4,1,9.6190810,6)) == 'outside'


@pytest.mark.parametrize('path', [
    'M4.4875 2 A2.8721 1.3055 30 0 0 7.5125 2 A2.8721 1.3055 30 1 1 6 4.1175 A2.8721 1.3055 30 0 1 4.4875 2 Z',
    # Four exact points on radius-5 circle, crossed order (not a simple lap).
    'M5 0 A5 5 30 0 1 -3 4 A5 5 30 0 1 3 4 A5 5 30 0 1 -5 0 A5 5 30 0 1 5 0 Z',
    # Repeated vertex and repeated traversal of the reference triangle.
    'M4.4875 2'+(' A2.8721 1.3055 30 0 1 7.5125 2 A2.8721 1.3055 30 1 1 6 4.1175 A2.8721 1.3055 30 0 1 4.4875 2')*2+' Z',
], ids=['mixed-sweep','crossed-circle','double-triangle'])
def test_non_simple_or_inconsistent_ring_fails_closed(path):
    try:
        d = drawing(path)
    except z.GeometryError:
        return
    assert d.boundary_certificate is None
    assert d.topology_status == 'unverified'
    assert d.analysis_error.total_bound_mm is None
    assert z.assess_containment(d,box(-20,-20,20,20)) == 'uncertain'
