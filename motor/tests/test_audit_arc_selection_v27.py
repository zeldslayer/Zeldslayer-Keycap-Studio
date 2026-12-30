"""Public seams: arc selection and fill on an exact quadratic triangle."""
import pytest
from shapely.geometry import box
import zks_geometry as z

P = ('4.4875 2', '7.5125 2', '6 4.1175')

@pytest.mark.parametrize('rule', ['nonzero', 'evenodd'])
@pytest.mark.parametrize('flags', [(0,1,0),(0,0,0),(1,1,0),(0,1,1),(1,0,1),(1,1,1),(1,0,0),(0,0,1)])
def test_arc_selection_and_fill(rule, flags):
    # Center (6+0.6048 sqrt(3),3.2348) lies left of chords 0->1
    # and 2->0, right of 1->2. Only (0,1,0) follows one positive lap.
    path = 'M'+P[0]+''.join(f' A2.8721 1.3055 30 {f} 1 {p}' for f,p in zip(flags, P[1:]+P[:1]))+' Z'
    source = f'<svg xmlns="http://www.w3.org/2000/svg" width="12mm" height="9mm" viewBox="0 0 12 9"><path fill-rule="{rule}" d="{path}"/></svg>'
    if flags == (0,1,0):
        d = z.import_svg(source)
        assert z.assess_containment(d,box(4.4760075,1.4070999,9.6190812,5.0625001)) == 'valid'
        assert z.assess_containment(d,box(4,1,9.6190810,6)) == 'outside'
    else:
        try:
            d = z.import_svg(source)
        except z.GeometryError:
            return
        assert d.boundary_certificate is None
        assert z.assess_containment(d,box(-20,-20,20,20)) == 'uncertain'
    assert d.topology_status == 'unverified'
    assert d.analysis_error.total_bound_mm is None
