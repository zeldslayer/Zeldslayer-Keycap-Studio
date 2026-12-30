import pytest
import zks_geometry as z
from shapely.geometry import box
B='M4.4875 2 A2.8721 1.3055 30 0 1 7.5125 2 A2.8721 1.3055 30 1 1 6 4.1175 A2.8721 1.3055 30 0 1 4.4875 2 Z'
cases={'B01':B,'B02':B.replace('2.8721 1.3055 30 1','1.3055 2.8721 120 1'),'B03':B.replace('30 1 1','150 1 1'),'B04':B.replace('2.8721 1.3055','2.8721 2.8721000001'),'B05':B.replace('6 4.1175','6 4.117500000001'),'B06':B.replace('6 4.1175','6 2'),'B07':B.replace('6 4.1175','6 2.000000000001'),'B08':B.replace('7.5125 2','7.5125000001 2'),'B09':B.replace('2.8721 1.3055','.5 .25'),'B10':B.replace('30 0 1','210 0 1'),'B11':B.replace('30 ','31 '),'B12':B.replace('30 ','45 ')}
@pytest.mark.parametrize("case,path", cases.items(), ids=list(cases))
def test_matrix_center_membership(case,path):
    source=f'<svg xmlns="http://www.w3.org/2000/svg" width="12mm" height="9mm" viewBox="0 0 12 9"><path d="{path}"/></svg>'
    d=z.import_svg(source)
    assert d.topology_status == 'unverified'
    assert d.analysis_error.total_bound_mm is None
    if case in ('B01','B02','B10'):
        assert z.assess_containment(d,box(4.4760075,1.4070999,9.6190812,5.0625001)) == 'valid'
        assert z.assess_containment(d,box(4,1,9.6190810,6)) == 'outside'
    else:
        assert d.boundary_certificate is None
        assert z.assess_containment(d,box(0,0,12,9)) == 'uncertain'
